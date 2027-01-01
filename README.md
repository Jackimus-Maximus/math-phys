# math-phys

Maths and physics problems for pen-and-paper problem solving, with minimal theory. Each problem has
a statement, a ladder of hints, a worked solution and an answer that can be checked by code.
Problems are written and independently verified by AI agents under a human's direction, and grouped
into printable sheets.

| Start here | |
|------------|---|
| [agent.md](agent.md) | How work is done in this repo, for agents and people |
| [docs/curriculum.md](docs/curriculum.md) | What the problems are for, and how they are written |
| [docs/problem-format.md](docs/problem-format.md) | What a problem file looks like |
| [docs/verification.md](docs/verification.md) | How a problem is checked before use |
| [docs/sheets.md](docs/sheets.md) | How problems become printable sheets |
| [docs/assessment.md](docs/assessment.md) | How progress is evidenced and reported (methodology only) |
| [skills/graph.yml](skills/graph.yml) | The skills problems are written for, and their prerequisites |

## Checks

```bash
uv sync
uv run python tools/check.py   # validates the skill graph, problems and sheets; re-runs every answer's check
uv run pytest -q
uv run python tools/render.py --preview ph-0001   # see how problems typeset -> build/preview.pdf
uv run python tools/render.py sheets/<id>.yml     # a sheet of verified problems -> build/<id>.pdf
```

Part of the Jackimus-Maximus organisation: repos for learning maths, physics, AI and agentic
development.
