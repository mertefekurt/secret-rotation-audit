<img src="assets/readme-cover.svg" alt="Secret Rotation Audit cover" width="100%" />

# Secret Rotation Audit

Find stale or ownerless secrets in rotation inventories.

![stack](https://img.shields.io/badge/stack-Python-dc2626?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-7c3aed?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-0891b2?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-b45309?style=flat-square)

## Workflow

1. Collect the review notes or exported records.
2. Run `secret-rotation-audit` against the file.
3. Read the findings in Markdown, or switch to JSON for automation.
4. Fail CI only at the severity level you care about.

## Checks

| Rule | Severity | What it catches |
| --- | --- | --- |
| `unknown-owner` | high | secret has no owner |
| `stale-rotation` | medium | secret rotation appears stale |
| `no-expiry` | low | secret has no expiry |

## Command line

```bash
python -m pip install -e ".[dev]"
secret-rotation-audit examples/sample.txt
secret-rotation-audit examples/sample.txt --json --fail-on medium
```

## Sample risky input

```text
secret stripe_live_key owner unknown rotated 2023 expires none
```

## Project shape

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
