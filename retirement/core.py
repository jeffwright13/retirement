from .models import Account
from .simulation import simulate_retirement

class RetirementPlanner:
    def __init__(self) -> None:
        self.accounts: list[Account] = []

    def add_account(self, account: Account) -> "RetirementPlanner":
        self.accounts.append(account)
        return self

    def run(self, start_date: str, end_date: str) -> dict:
        return simulate_retirement(self.accounts, start_date, end_date)