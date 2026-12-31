# secret-rotation-audit

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check secret-rotation-audit`. This repository is archived.

Find stale or ownerless secrets in rotation inventories.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `unknown-owner` | high | Secret has no owner | Assign an owning team and escalation path |
| `stale-rotation` | medium | Secret rotation appears stale | Rotate the secret and record next rotation date |
| `no-expiry` | low | Secret has no expiry | Add expiry or rotation cadence metadata |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/secret-rotation-audit.git
cd secret-rotation-audit
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
secret stripe_live_key owner unknown rotated 2023 expires none
```

```bash
secret-rotation-audit examples/sample.txt
```

```text
# secret-rotation-audit report

- risk level: **high**
- score: `9`
- records scanned: `1`

## Findings

- **high** `unknown-owner` in `line:1`: secret has no owner
  - next: Assign an owning team and escalation path.
- **medium** `stale-rotation` in `line:1`: secret rotation appears stale
  - next: Rotate the secret and record next rotation date.
- **low** `no-expiry` in `line:1`: secret has no expiry
  - next: Add expiry or rotation cadence metadata.
```

A record that passes every check looks like this:

```text
secret webhook_key owner platform rotated 2026-06 expires 2026-09
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/secret_rotation_audit/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
