# BayesianDraft

[![CI](https://github.com/sre0089/BayesianDraft/actions/workflows/ci.yml/badge.svg)](https://github.com/sre0089/BayesianDraft/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Take a running back now or wait until the draft snakes back to you?

BayesianDraft tracks your fantasy football draft as you enter picks. It shows
who's available, how each player fits your roster and what you might give up
by waiting another round.

![Two states of the sample draft. Drafting Example RB One moves the board to pick 2 and changes the recommendation to Example WR One.](docs/draft.gif)

In the [sample draft](#quick-start), press `d` on Example RB One.
With 11 players left, Example WR One moves to the top. Press `u` to undo the pick.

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

Look at **Your Strategy Outcomes**. Taking a quarterback next gives the most
projected points on average (312.5). Taking a running back gives fewer points
(285) but a bigger advantage over a replacement at that position (100 vs. 17.5).
That's why the two rankings disagree. These eight simulations use made-up
players, so the percentages won't tell you your odds on draft day.

[Recommendation rules](docs/recommendations.md) · [Simulation assumptions](docs/simulation.md)

</details>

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

<details>
<summary>Terminal screenshots</summary>

### Summary

![BayesianDraft TUI summary view](docs/assets/tui-summary.png)

### Rankings

![BayesianDraft rankings view](docs/assets/tui-rankings.png)

### Recommendations

![BayesianDraft recommendations view](docs/assets/tui-recommendations.png)

</details>

## Before draft day

Import your player data and generate any large simulation banks ahead of time.
You'll enter picks manually. The estimates of who's likely to be available
depend on the opponent model and haven't been calibrated against real drafts.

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
