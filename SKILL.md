---
name: ai-agent-memory-directory
description: Curated, machine-readable directory and pure-stdlib CLI for discovering, filtering, and exporting AI agent memory frameworks, knowledge-graph memory systems, and managed memory services.
---

# ai-agent-memory-directory

Query, filter, export, and regenerate a curated catalog of long-term, persistent, epistemic, and graph-structured memory systems for AI agents using a zero-dependency Python 3.10+ CLI (`mem-dir`).

## Guardrails

- Keep runtime code strictly pure-stdlib with zero third-party dependencies and zero vendored upstream code.
- Record verified SPDX licenses for open-source memory frameworks (`open_source=True`) and `"Proprietary"` for hosted platforms (`open_source=False`).
- Regenerate `README.md` via `python3 main.py generate` whenever `data.py` or `report.py` changes so `README.md` matches `report.generate()`.
- Use continuous `0-100` Analog Confidence, Signal Strength, and Contention terminology when describing organizational memory and epistemic scoring systems.

## CLI Workflow

1. List all agent memory systems or filter by category/source model:
   `python3 main.py list` or `python3 main.py list --open-source`
2. Search across names, organizations, notes, and tags:
   `python3 main.py search epistemic`
3. Export machine-readable JSON or CSV snapshots:
   `python3 main.py export --format json > memory.json`
4. Regenerate `README.md` and run unit tests:
   `python3 main.py generate && python3 -m pytest -q`
