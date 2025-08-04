from dataclasses import dataclass

@dataclass
class Account:
    name: str
    balance: float
    interest_rate: float = 0.0
    fee_rate: float = 0.0
    tax_deferred: bool = False

    def apply_growth(self) -> None:
        gross = self.balance * (self.interest_rate / 12)
        fees = self.balance * (self.fee_rate / 12)
        self.balance += gross - fees