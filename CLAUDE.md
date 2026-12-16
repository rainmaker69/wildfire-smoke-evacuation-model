# Notes for agents working in this repo

* Setup: `python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"`; test with
  `.venv/bin/pytest`; lint with `.venv/bin/ruff check src tests && .venv/bin/ruff format src tests`.
* Work milestone by milestone from ROADMAP.md; tick boxes and update the README status table.
* Never weaken an acceptance threshold or reference value to make a test pass; thresholds
  are stated in the README and changed only on the user's instruction.
* Stubs raise `NotImplementedError` and are listed in `tests/test_stubs.py`; remove an entry
  there when implementing it and add real tests.
* Fire-behavior code uses US customary units internally; everything else is SI.
* Sample data in `data/samples/` is synthetic; do not present results on it as validation.
