from retirement.core import RetirementPlanner
from retirement.models import Account

def test_simulation_basic_growth() -> None:
    planner = RetirementPlanner().add_account(
        Account(name="Test IRA", balance=100000, interest_rate=0.06)
    )

    results = planner.run("2025-01", "2025-12")

    assert "2025-12" in results
    assert results["2025-12"]["Test IRA"] > 100000