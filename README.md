# SessionFlow

Offline prototype of versioned, opt-in UI experience selection by session and sector (`dockuri/sessionflow`).

No runtime dependencies, browser tracking, user profiling, network calls, or live routing. Recommendations are preview-only (`authority: false`).

## Quick start

Run the offline unit tests:

```bash
python3 -B -m unittest -v test_sessionflow.py
```

Verify fixture integrity:

```bash
sha256sum -c SHA256SUMS
```

Run the native CoTutorial fixture (`cotutorial` CLI required, writes receipt artifacts):

```bash
bash start.sh
```

## Included prototype

- `sessionflow/__init__.py` — immutable `Variant` and `Preference` dataclasses, deterministic `recommend()` preview state machine, and privacy-minimized `aggregate()` cohort reporting (suppresses cohorts smaller than `minimum`, default `5`).
- `test_sessionflow.py` — 14 offline unit tests covering vertical isolation, contract consent, explicit simpler variant offer, rollback preference, duplicate detection, and small-cohort suppression.
- `cotutorial.json` & `start.sh` — native runnable CoTutorial v1 JSON fixture (`cotutorial.tutorial/v1`).
- `scenarios/*.cotutorial.md` — five human-readable draft scenario files (`01-analyze-session` through `05-readback`). Direct `*.cotutorial.md` discovery/execution is not yet natively supported by CoTutorial and is not claimed here.
- `PLAN.md` & `START.md` — design notes and proposed integration boundaries (`dockuri/urifront`, `wellmanifest/registry`, `policy-dsl`, `uritime/urireflect`, `wellmanifest/deployment`, `cotutorial/cotutorial`, pilot `prototypowanie/szybkawycena`).

## Status

Version `0.1.0` — local synthetic prototype imported for scope `r6.88`. Not a live deployment or production rollout.

## Documentation

See the [documentation index](docs/README.md) and [error catalog](errors/README.md).
