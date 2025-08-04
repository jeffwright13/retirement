retirement/
├── __init__.py
├── core.py              # Core models and logic (Assets, Events, Simulator)
├── events.py            # Deposit, Withdrawal, Growth events
├── models.py            # Asset, Account, and Balance classes
├── simulation.py        # Simulation engine that runs month-by-month
├── utils.py             # Time/date handling, rounding, helpers
tests/
├── __init__.py
├── test_simulation.py   # Main TDD tests
├── test_asset_models.py # Tests for asset growth and events
pyproject.toml
.pre-commit-config.yaml