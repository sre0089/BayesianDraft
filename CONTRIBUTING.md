# Contributing

Thanks for checking out BayesianDraft. This is a small local-first project, so the best contributions are usually focused: a clearer command, a tighter test, a better explanation, or one draft-room improvement that is easy to review.

## Before You Change Code

- Skim the README and the doc page closest to the thing you want to touch.
- Check whether there is already a script or helper for the workflow.
- Keep real league data local. Public examples should use anonymized managers and synthetic fixtures.

## How To Work

- Make one meaningful change at a time.
- Prefer boring, readable code over clever abstractions.
- Keep scoring, draft state, and simulations deterministic when possible.
- Use fixtures in tests instead of live services.
- Add tests when behavior changes, especially around draft state, recommendations, simulation, or data loading.

## Local Checks

Install the Python development dependencies and run the backend checks:

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
mypy bayesiandraft apps/api/src scripts
PYTHONPATH=. python scripts/privacy_scan.py
```

For the web app, run these from the repository root:

```bash
npm ci
npm test
npm run lint
npm --workspace apps/web run build
```

For a broader local sweep:

```bash
PYTHONPATH=.:apps/api/src python scripts/ci_local.py
```

To exercise the sample draft from the terminal, run:

```bash
python -m scripts.draft_summary
python -m scripts.league_report
python -m scripts.sim_benchmark
```

## Screenshots

Use the public league configuration and sample players when capturing the terminal UI:

```bash
python -m scripts.draft_tui --league-config configs/leagues/espn_2026.yaml --no-autosave
```

Capture the Summary, Rankings, or Recommendations view and crop the image to the terminal.
The README uses the PNGs in `docs/assets/`.

## League privacy

Please do not commit:

- real manager names
- private league exports
- ESPN cookies or tokens
- API keys
- local draft saves
- raw downloaded datasets
- `node_modules`, virtual environments, caches, or build output

If you want the TUI to show your real league names, use a local ignored config such as:

```text
configs/leagues/espn_2026.local.yaml
```

The privacy check verifies the numbered manager labels in public league configurations.
For a local name scan, put one name per line in the ignored
`configs/private-manager-names.txt` and run `python -m scripts.privacy_scan`. Findings
identify the file and line. Git-ignored local data is excluded.

## Pull Requests

A good PR includes:

- what changed
- how you tested it
- any limitations or follow-up work

Small PRs are much easier to review than large cleanups mixed with feature work.
