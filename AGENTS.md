# AGENTS.md — dockuri/sessionflow

Offline synthetic prototype for versioned, opt-in UI experience selection and privacy-minimized aggregate cohort reporting.

## Constraints
- No browser tracking, fingerprinting, identity inference, user data, network calls, or live routing.
- `recommend()` returns preview recommendations only (`authority: false`); it does not deploy or apply updates.
- Do not modify files covered by `SHA256SUMS` without updating checksums intentionally.
- `*.cotutorial.md` files are draft human-readable scenarios; `cotutorial.json` is the native runnable fixture.

## Verification
- Checksums: `sha256sum -c SHA256SUMS`
- Unit tests: `python3 -B -m unittest -v test_sessionflow.py`
- Governance: `wellman check`

## Delivery
- Follow `/home/tom/github/wellmanifest/STANDARDS.md` and `wellmanifest/new-project`.
- Work on ticket branches and open pull requests against `main`; do not self-approve or merge via personal `gh pr merge` / `gh pr review`.
