# Secret Rotation Audit

![Secret Rotation Audit cover](assets/readme-cover.svg)

Find stale or ownerless secrets in rotation inventories. It keeps the review small: one input file, a short list of findings, and enough context to fix the line that caused the warning.

## Rule ledger

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `unknown-owner` | high | secret has no owner | Assign an owning team and escalation path. |
| `stale-rotation` | medium | secret rotation appears stale | Rotate the secret and record next rotation date. |
| `no-expiry` | low | secret has no expiry | Add expiry or rotation cadence metadata. |

## Tiny fixture

```text
risky: secret stripe_live_key owner unknown rotated 2023 expires none
clean: secret webhook_key owner platform rotated 2026-06 expires 2026-09
```

## Fresh clone path

```bash
git clone https://github.com/mertefekurt/secret-rotation-audit.git
cd secret-rotation-audit
python -m pip install -e ".[dev]"
secret-rotation-audit examples/sample.txt
```

## Inspection line

![Workflow diagram](assets/readme-diagram.svg)
