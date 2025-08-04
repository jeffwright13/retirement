from .models import Account
from datetime import datetime
from dateutil.relativedelta import relativedelta

def simulate_retirement(accounts: list[Account], start_date: str, end_date: str) -> dict:
    current = datetime.strptime(start_date, "%Y-%m")
    end = datetime.strptime(end_date, "%Y-%m")
    result = {}

    while current <= end:
        date_key = current.strftime("%Y-%m")
        result[date_key] = {}

        for account in accounts:
            account.apply_growth()
            result[date_key][account.name] = account.balance

        current += relativedelta(months=1)

    return result