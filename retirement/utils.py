from datetime import datetime
from dateutil.relativedelta import relativedelta

def month_range(start: str, end: str) -> list[str]:
    """
    Generate a list of 'YYYY-MM' strings from start to end inclusive.
    """
    current = datetime.strptime(start, "%Y-%m")
    stop = datetime.strptime(end, "%Y-%m")
    months = []

    while current <= stop:
        months.append(current.strftime("%Y-%m"))
        current += relativedelta(months=1)

    return months

def round2(val: float) -> float:
    """
    Round a float to two decimal places.
    """
    return round(val, 2)