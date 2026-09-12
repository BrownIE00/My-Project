"""
Mocked automation for the Email Micro-Service QA assessment.

The assessment does not provide a live server, so the API boundary
is simulated and the expected API contract is validated.
"""

import re

import pytest


EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def mock_send_email(payload, queue_full=False):
    """
    Simulates the expected POST /send-email API behaviour.
    """

    if queue_full:
        return 503, {"error": "Queue unavailable"}

    required_fields = ("to", "subject", "body")

    if any(field not in payload for field in required_fields):
        return 400, {"error": "Missing required field"}

    if not isinstance(payload["to"], str):
        return 400, {"error": "Invalid email address"}

    if not EMAIL_RE.match(payload["to"]):
        return 400, {"error": "Invalid email address"}

    if payload["subject"] is None or payload["body"] is None:
        return 400, {"error": "Invalid field"}

    return 202, {"status": "accepted"}


VALID_PAYLOAD = {
    "to": "user@example.com",
    "subject": "Welcome!",
    "body": "Thanks for signing up.",
}


def test_valid_request_returns_202():
    status, response = mock_send_email(VALID_PAYLOAD)

    assert status == 202
    assert response["status"] == "accepted"


@pytest.mark.parametrize(
    "email",
    [
        "invalid-email",
        "user@",
        "@example.com",
        "user@domain",
        "",
    ],
)
def test_invalid_email_returns_400(email):
    payload = {
        **VALID_PAYLOAD,
        "to": email,
    }

    status, _ = mock_send_email(payload)

    assert status == 400


def test_missing_to_returns_400():
    payload = {
        key: value
        for key, value in VALID_PAYLOAD.items()
        if key != "to"
    }

    status, _ = mock_send_email(payload)

    assert status == 400


def test_missing_subject_returns_400():
    payload = {
        key: value
        for key, value in VALID_PAYLOAD.items()
        if key != "subject"
    }

    status, _ = mock_send_email(payload)

    assert status == 400


def test_missing_body_returns_400():
    payload = {
        key: value
        for key, value in VALID_PAYLOAD.items()
        if key != "body"
    }

    status, _ = mock_send_email(payload)

    assert status == 400


def test_queue_full_returns_503():
    status, _ = mock_send_email(
        VALID_PAYLOAD,
        queue_full=True,
    )

    assert status == 503
