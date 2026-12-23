## What and why

<!-- One issue per pull request. -->

Fixes #

## How I tested it

- [ ] `uv run pytest -m "not slow and not integration and not performance"`
- [ ] `uv run black --check fast_crewai tests && uv run isort --check-only fast_crewai tests && uv run flake8 fast_crewai tests --max-line-length=100 --extend-ignore=E203,W503`
- [ ] If I touched `src/lib.rs`: `cargo fmt --all -- --check`, `cargo clippy --all-targets`, `uv run maturin develop` and the tests above with the extension built
- [ ] Both code paths (Rust extension and Python fallback) behave the same, or the difference is documented

## Checklist

- [ ] User-facing change noted under `Unreleased` in `CHANGELOG.md`
- [ ] No new performance figures without a reproducible benchmark
- [ ] A coding agent helped with this change (say which, if so)
