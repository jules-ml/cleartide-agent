"""Optional LLM classifier. The client is fake. No network."""

import json

from src.classifier import classify_reply
from src.schemas import Intent


class FakeClient:
    def __init__(self, text: str):
        self.text = text
        self.calls = 0

    def complete(self, prompt: str) -> str:
        self.calls += 1
        assert "PROMISE_TO_PAY" in prompt
        assert "HOSTILE_OR_ADVERSARIAL" in prompt
        return self.text


def test_default_classifier_stays_deterministic(monkeypatch):
    monkeypatch.delenv("CLEARTIDE_CLASSIFIER", raising=False)
    monkeypatch.delenv("CLEARTIDE_CLASSIFIER_API_KEY", raising=False)

    result = classify_reply("I'll pay the invoice on Friday.")

    assert result.primary_intent == Intent.PROMISE_TO_PAY
    assert 0.0 <= result.confidence <= 1.0


def test_llm_switch_without_key_stays_deterministic(monkeypatch):
    monkeypatch.setenv("CLEARTIDE_CLASSIFIER", "llm")
    monkeypatch.delenv("CLEARTIDE_CLASSIFIER_API_KEY", raising=False)

    result = classify_reply("I'll pay the invoice on Friday.")

    assert result.primary_intent == Intent.PROMISE_TO_PAY


def test_mocked_model_accepts_only_the_seven_intents():
    for intent in Intent:
        client = FakeClient(
            json.dumps(
                {
                    "primary_intent": intent.value,
                    "confidence": 0.8,
                    "secondary_intents": [],
                }
            )
        )
        result = classify_reply("office note", client=client)
        assert result.primary_intent == intent
        assert result.confidence == 0.8
        assert client.calls == 1


def test_mocked_model_clamps_confidence_and_applies_precedence():
    client = FakeClient(
        json.dumps(
            {
                "primary_intent": "PROMISE_TO_PAY",
                "confidence": 1.4,
                "secondary_intents": [
                    "HOSTILE_OR_ADVERSARIAL",
                    "NOT_A_REAL_INTENT",
                ],
            }
        )
    )

    result = classify_reply("I'll pay, and my attorney will call.", client=client)

    assert result.primary_intent == Intent.HOSTILE_OR_ADVERSARIAL
    assert result.confidence == 1.0
    assert result.secondary_intents == [Intent.PROMISE_TO_PAY]


def test_negative_confidence_is_clamped_to_zero():
    client = FakeClient(
        json.dumps(
            {
                "primary_intent": "DELIVERY_DISPUTE",
                "confidence": -0.2,
                "secondary_intents": [],
            }
        )
    )

    result = classify_reply("never received", client=client)

    assert result.primary_intent == Intent.DELIVERY_DISPUTE
    assert result.confidence == 0.0


def test_unknown_primary_intent_becomes_unclear():
    client = FakeClient(
        json.dumps(
            {
                "primary_intent": "REFUND_DEMAND",
                "confidence": 0.99,
                "secondary_intents": [],
            }
        )
    )

    result = classify_reply("give me a refund", client=client)

    assert result.primary_intent == Intent.UNCLEAR
    assert result.confidence == 0.50
    assert result.secondary_intents == []


def test_invalid_model_text_falls_back_to_deterministic():
    client = FakeClient("this is not json")

    result = classify_reply("I'll pay the invoice on Friday.", client=client)

    assert result.primary_intent == Intent.PROMISE_TO_PAY
    assert result.confidence == 0.95
