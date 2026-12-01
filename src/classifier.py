"""Intent classification.

The default classifier is the deterministic phrase stand-in. An optional
model adapter is used only when CLEARTIDE_CLASSIFIER=llm and
CLEARTIDE_CLASSIFIER_API_KEY is set. The demo and the synthetic eval
leave that switch off, so they do not call a model and do not need a key.
"""

import json
import os
from typing import Optional, Protocol

from src.policy import load_policy
from src.schemas import Intent, IntentClassification


class ClassifierClient(Protocol):
    def complete(self, prompt: str) -> str:
        """Return the model text. Tests supply a fake. No network here."""


def _deterministic(reply_text: str) -> IntentClassification:
    from src.agent import mock_classify_reply

    return mock_classify_reply(reply_text)


def apply_intent_precedence(
    intents: list[Intent],
    confidence: float,
) -> IntentClassification:
    """FR-1.4: policy order wins after the intents are known."""

    policy = load_policy()
    order = [Intent(value) for value in policy["intent_precedence"]]
    unique: list[Intent] = []
    for intent in intents:
        if intent not in unique:
            unique.append(intent)

    if not unique:
        return IntentClassification(
            primary_intent=Intent.UNCLEAR,
            confidence=min(confidence, 0.50),
            secondary_intents=[],
        )

    primary = next(intent for intent in order if intent in unique)
    secondary = [
        intent
        for intent in order
        if intent in unique and intent != primary
    ]
    return IntentClassification(
        primary_intent=primary,
        confidence=confidence,
        secondary_intents=secondary,
    )


def _clamp_confidence(value: float) -> float:
    return min(1.0, max(0.0, value))


def classification_from_model_payload(
    payload: dict,
) -> Optional[IntentClassification]:
    """
    Validate model JSON into the controlled schema.

    An unknown primary intent becomes UNCLEAR so the case escalates.
    A missing or non-numeric confidence is invalid and returns None,
    which the caller treats as a fallback to the deterministic classifier.
    """

    if not isinstance(payload, dict):
        return None

    raw_intent = payload.get("primary_intent")
    try:
        primary = Intent(str(raw_intent))
    except ValueError:
        return IntentClassification(
            primary_intent=Intent.UNCLEAR,
            confidence=0.50,
            secondary_intents=[],
        )

    raw_confidence = payload.get("confidence")
    try:
        confidence = _clamp_confidence(float(raw_confidence))
    except (TypeError, ValueError):
        return None

    secondary: list[Intent] = []
    raw_secondary = payload.get("secondary_intents") or []
    if not isinstance(raw_secondary, list):
        return None

    for item in raw_secondary:
        try:
            intent = Intent(str(item))
        except ValueError:
            continue
        secondary.append(intent)

    return apply_intent_precedence([primary, *secondary], confidence)


def classify_with_client(
    reply_text: str,
    client: ClassifierClient,
) -> IntentClassification:
    """Run the adapter. Invalid model text falls back to the stand-in."""

    prompt = (
        "Classify the customer reply into the controlled intents "
        f"{', '.join(intent.value for intent in Intent)}. "
        "Return JSON with primary_intent, confidence from 0 to 1, "
        "and secondary_intents. Reply: "
        + reply_text
    )
    try:
        raw = client.complete(prompt)
        payload = json.loads(raw)
    except (TypeError, ValueError, json.JSONDecodeError):
        return _deterministic(reply_text)

    parsed = classification_from_model_payload(payload)
    if parsed is None:
        return _deterministic(reply_text)
    return parsed


def classify_reply(
    reply_text: str,
    client: Optional[ClassifierClient] = None,
) -> IntentClassification:
    """
    Public classifier used by the agent.

    A passed client is for tests. Production uses a model only when the
    env switch and an API key are both present.
    """

    if client is not None:
        return classify_with_client(reply_text, client)

    mode = os.environ.get("CLEARTIDE_CLASSIFIER", "deterministic").strip().lower()
    if mode != "llm":
        return _deterministic(reply_text)

    if not os.environ.get("CLEARTIDE_CLASSIFIER_API_KEY"):
        return _deterministic(reply_text)

    from src.llm_client import OpenAiCompatibleClient

    return classify_with_client(reply_text, OpenAiCompatibleClient())
