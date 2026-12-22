# BayesianDraft

[![CI](https://github.com/sre0089/BayesianDraft/actions/workflows/ci.yml/badge.svg)](https://github.com/sre0089/BayesianDraft/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
![License](https://img.shields.io/badge/license-MIT-green)

BayesianDraft is a local-first fantasy football draft assistant for live snake drafts.

You enter picks as they happen. BayesianDraft keeps the board, rosters, and recommendations updated, then explains why it likes a player instead of just handing you a static ranking.

![Two states of the sample draft. Drafting Example RB One moves the board to pick 2 and changes the recommendation to Example WR One.](docs/draft.gif)

**Try one pick.** Start the [terminal quickstart](#quick-start) with the bundled synthetic
players. Press `d` on Example RB One. The available pool shrinks from 12 to 11 and
Example WR One becomes the suggested pick. Press `u` to rewind. This tiny fixture
illustrates a decision, not a complete season.

<details>
<summary>How the suggestion changes and how to simulate alternatives</summary>

```mermaid
flowchart LR
  A[Record pick] --> B[Update available players and rosters]
  B --> C[Score value, need and scarcity]
  C --> D[Compare picking now with waiting]
  D --> E[Recommendation and score breakdown]
```

After installation, run this short rehearsal from the repository root:

```bash
python -m scripts.analyze_draft_paths --simulations 8 --seed 11
```

The report separates manager results, next-position strategies and risk. In this fixture,
the running back strategy leads by average value over replacement, while quarterback leads
by average points. The metrics answer different questions. Eight paths are enough to
explore the report, too few to estimate real draft odds.

[Recommendation rules](docs/recommendations.md) · [Simulation assumptions](docs/simulation.md)

</details>

## What It Helps With

- Track a full draft with manual picks, undo/redo, save/load, and roster views.
- See the best current pick from the live board.
- Compare position-specific options when roster need and player value conflict.
- Understand recommendations through value, need, tier, ADP, risk, and opportunity-cost breakdowns.
- Run seeded simulations and path-bank analysis for extra draft-day context.

## Quick Start

From the repository root, use Python 3.12 or later in a virtual environment.
Install the Python package and start a terminal draft with the included sample players:

```bash
python -m pip install -e .
python -m scripts.draft_tui
```

The fixture is only for trying the workflow. For a real draft, pull or import a player snapshot:

```bash
python -m scripts.pull_dynastyprocess
python -m scripts.draft_tui \
  --snapshot data/processed/dynastyprocess_rankings_2026.json
```

### Browser draft room

To run the web app, use Node.js 22 and start the development server from the repository root:

```bash
npm ci
npm run dev
```

## Draft Room Basics

The TUI starts at pick 1. Enter every pick as it happens, including other managers' picks before your slot. The recommendation updates after each pick.

Core controls:

- Arrow keys: move around
- Enter or `d`: draft selected player
- `/`: live search
- `[` and `]`: position filters
- `u` / `r`: undo and redo
- `s`: save
- `q`: quit

More TUI details: [docs/cli.md](docs/cli.md)

## How Recommendations Work

BayesianDraft scores available players using:

- projected value over replacement
- your open roster needs, including Flex
- tier quality and tier drop-off
- ADP value
- chance the player makes it back to your next pick
- path-bank opportunity cost, when loaded
- penalties for early K/DST or awkward roster construction

The full methodology is in [docs/math-methodology.md](docs/math-methodology.md). A more practical recommendation guide is in [docs/recommendations.md](docs/recommendations.md).

## Screenshots

### Summary

![BayesianDraft TUI summary view](docs/assets/tui-summary.png)

### Rankings

![BayesianDraft rankings view](docs/assets/tui-rankings.png)

### Recommendations

![BayesianDraft recommendations view](docs/assets/tui-recommendations.png)

## Project Layout

- `bayesiandraft/`: core Python engine.
- `apps/api/`: local FastAPI app.
- `apps/web/`: React/Vite draft room.
- `configs/`: public-safe league config.
- `data/`: synthetic fixtures plus ignored local data folders.
- `docs/`: architecture, CLI, methodology, data, and simulation notes.
- `scripts/`: local import, simulation, validation, and draft-room commands.
- `tests/`: Python tests, with app-specific tests under `apps/`.

## Current Limits

- The main workflow is manual pick entry. ESPN sync is not required.
- The committed player data is synthetic; real draft use needs an imported or pulled snapshot.
- Availability, opponent behavior, and simulations are transparent baselines, not calibrated probabilities.
- Large path banks are best generated before draft time.

## More Docs

- [Documentation index](docs/README.md)
- [Architecture](docs/architecture.md)
- [Simulation and path banks](docs/simulation.md)
- [Data import](docs/data-import.md)
- [Contributing](CONTRIBUTING.md)

## Privacy

BayesianDraft is designed to keep real league data local. Do not commit private league exports, API keys, ESPN cookies, local draft saves, raw downloaded datasets, or real manager names.

For local manager names, use an ignored file like:

```text
configs/leagues/espn_2026.local.yaml
```
