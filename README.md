# Secret Rotation Audit

Find stale or ownerless secrets in rotation inventories. The idea is simple: give Secret Rotation Audit the local file or fixture, get a readable result, and decide what needs attention before the next handoff.

<img src="assets/readme-cover.svg" alt="Secret Rotation Audit cover" width="100%" />

## Review checklist

- [ ] secret has no owner (`unknown-owner`, high)
- [ ] secret rotation appears stale (`stale-rotation`, medium)
- [ ] secret has no expiry (`no-expiry`, low)

## Command path

```bash
git clone https://github.com/mertefekurt/secret-rotation-audit.git
cd secret-rotation-audit
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
secret-rotation-audit examples/sample.txt
secret-rotation-audit examples/sample.txt --json
```

## Fixture worth keeping

```text
secret stripe_live_key owner unknown rotated 2023 expires none
```

## Files I look at first

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
