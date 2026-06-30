# secret-rotation-audit

**Field Guide.** Find stale or ownerless secrets in rotation inventories.

## Problem Pattern

Secrets age silently until an incident forces a rush. This CLI checks rotation inventories for stale credentials and missing owners.

## Checks

`secret-rotation-audit` accepts secret inventory CSV, JSONL, or notes in text, JSON, JSONL, or CSV form.

## Local Setup

```bash
python -m pip install -e ".[dev]"
secret-rotation-audit examples/sample.txt
secret-rotation-audit examples/sample.txt --json --fail-on medium
```

## Walkthrough

| Rule | Severity | Meaning |
|---|---:|---|
| `unknown-owner` | high | secret has no owner |
| `stale-rotation` | medium | secret rotation appears stale |
| `no-expiry` | low | secret has no expiry |

## Verification

```bash
ruff check .
pytest
python -m secret_rotation_audit --help
```

License: MIT

### Example Input

```text
secret stripe_live_key owner unknown rotated 2023 expires none
```

### Architecture

`cli.py` reads files, `core.py` evaluates records, and `rules.py` keeps the secret-rotation-audit policy surface explicit.
