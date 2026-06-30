from __future__ import annotations

from secret_rotation_audit.models import Rule

PROJECT_NAME = 'secret-rotation-audit'
SUMMARY = 'Find stale or ownerless secrets in rotation inventories.'
SAMPLE_RISK = 'secret stripe_live_key owner unknown rotated 2023 expires none'
SAMPLE_CLEAN = 'secret webhook_key owner platform rotated 2026-06 expires 2026-09'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "endpoint", "service", "job", "route", "event")

RULES = (
    Rule(
        code='unknown-owner',
        severity='high',
        pattern='\\bowner\\s*(unknown|none|null)\\b',
        message='secret has no owner',
        recommendation='Assign an owning team and escalation path.',
    ),
    Rule(
        code='stale-rotation',
        severity='medium',
        pattern='\\brotated\\s*20(1[0-9]|2[0-4])\\b',
        message='secret rotation appears stale',
        recommendation='Rotate the secret and record next rotation date.',
    ),
    Rule(
        code='no-expiry',
        severity='low',
        pattern='\\bexpires\\s*(none|null|missing)\\b',
        message='secret has no expiry',
        recommendation='Add expiry or rotation cadence metadata.',
    ),
)
