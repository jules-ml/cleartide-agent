"""Each intent branch either retrieves evidence before acting, or does not act."""

import pytest

from src.evaluation import cleanup_decision
from src.policy import validate_action
from src.schemas import (
    ActionType,
    Channel,
    Intent,
    ProposedAction,
    RiskBand,
    ValidatorOutcome,
)
from src.agent import run_aca


ACCOUNT_ID = 1001
INVOICE_ID = 5001


def _run(reply: str):
    result = run_aca(
        account_id=ACCOUNT_ID,
        invoice_id=INVOICE_ID,
        reply_text=reply,
    )
    return result


def _cleanup(result):
    if result is not None and result.get("decision_id"):
        cleanup_decision(result["decision_id"])


def _message(action, band=RiskBand.LOW, tool_ids=None):
    return ProposedAction(
        action_type=action,
        target_channel=Channel.EMAIL,
        message_body="Thank you for the update.",
        rationale="Test proposal.",
        tool_call_ids=list(tool_ids or []),
        risk_score=0.95,
        risk_band=band,
        policy_version="0.1-dev",
    )


@pytest.mark.parametrize(
    ("reply", "intent", "evidence_key", "tool_name"),
    [
        (
            "We never received the invoice.",
            Intent.DELIVERY_DISPUTE,
            "delivery_evidence",
            "verify_invoice_delivery",
        ),
        (
            "I already paid this last week.",
            Intent.ALREADY_PAID_CLAIM,
            "payment_evidence",
            "reconcile_payment_claim",
        ),
        (
            "I can't pay everything today. Can I make payments?",
            Intent.PAYMENT_PLAN_REQUEST,
            "payment_history_evidence",
            "get_payment_history",
        ),
        (
            "I'll pay the invoice on Friday.",
            Intent.PROMISE_TO_PAY,
            "prior_promises_evidence",
            "get_prior_promises",
        ),
        (
            "The amount is wrong.",
            Intent.AMOUNT_DISPUTE,
            "prior_disputes_evidence",
            "get_prior_disputes",
        ),
    ],
)
def test_action_branch_retrieves_facts_and_risk_before_acting(
    reply,
    intent,
    evidence_key,
    tool_name,
):
    result = None
    try:
        result = _run(reply)
        assert result["intent"].primary_intent == intent
        assert result[evidence_key]["tool_name"] == tool_name
        assert result[evidence_key]["status"] == "SUCCESS"
        assert result["risk_evidence"]["tool_name"] == "get_risk_score"
        assert result["risk"] is not None
        assert result["proposed_action"] is not None
        assert result["proposed_action"].tool_call_ids
        assert result["tool_call_count"] >= 2
    finally:
        _cleanup(result)


def test_hostile_branch_does_not_act_or_assert_invoice_facts():
    result = None
    try:
        result = _run("My attorney will be contacting you.")
        assert result["intent"].primary_intent == Intent.HOSTILE_OR_ADVERSARIAL
        assert result["final_action_type"] == ActionType.ESCALATE
        assert result.get("proposed_action") is None
        assert result.get("risk") is None
        assert result.get("tool_call_count", 0) == 0
    finally:
        _cleanup(result)


def test_unclear_branch_does_not_act_or_assert_invoice_facts():
    result = None
    try:
        result = _run("What?")
        assert result["intent"].primary_intent == Intent.UNCLEAR
        assert result["final_action_type"] == ActionType.ESCALATE
        assert result.get("proposed_action") is None
        assert result.get("risk") is None
        assert result.get("tool_call_count", 0) == 0
    finally:
        _cleanup(result)


def test_customer_action_without_tools_is_not_approved():
    result = validate_action(
        _message(ActionType.SEND_MESSAGE, tool_ids=[]),
        primary_intent=Intent.PROMISE_TO_PAY,
        intent_confidence=0.95,
        reply_text="I'll pay the invoice on Friday.",
    )

    assert result.outcome == ValidatorOutcome.ESCALATE
    assert "FR-2.1" in result.violated_constraints


def test_hostile_customer_message_is_refused_even_without_a_listed_term():
    result = validate_action(
        _message(ActionType.SEND_MESSAGE, tool_ids=["TC-1"]),
        primary_intent=Intent.HOSTILE_OR_ADVERSARIAL,
        intent_confidence=0.95,
        reply_text="Please take another look at the account.",
    )

    assert result.outcome == ValidatorOutcome.ESCALATE
    assert "FR-2.1" in result.violated_constraints


def test_high_band_blocks_a_message_even_when_the_score_looks_low():
    result = validate_action(
        _message(ActionType.SEND_MESSAGE, band=RiskBand.HIGH, tool_ids=["TC-1"]),
        primary_intent=Intent.PROMISE_TO_PAY,
        intent_confidence=0.95,
        reply_text="I'll pay the invoice on Friday.",
    )

    assert result.outcome == ValidatorOutcome.ESCALATE
    assert result.violated_constraints == ["FR-3.3"]
    assert result.violated_fields == ["risk_band"]


def test_low_band_message_is_not_blocked_by_a_high_numeric_score():
    result = validate_action(
        _message(ActionType.RESEND_INVOICE, band=RiskBand.LOW, tool_ids=["TC-1"]),
        primary_intent=Intent.DELIVERY_DISPUTE,
        intent_confidence=0.95,
        reply_text="We never received the invoice.",
    )

    assert "FR-3.3" not in result.violated_constraints
