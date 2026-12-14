"""Monthly discharge summary reporting functions."""
from collections import Counter
from datetime import date
from healthcare.discharge import Discharge

def generate_monthly_discharge_summary(records: list[Discharge], year: int, month: int) -> dict:
    """Return a summary for discharges in the requested calendar month."""
    if not 1 <= month <= 12:
        raise ValueError("Month must be between 1 and 12")
    if year < 1:
        raise ValueError("Year must be a positive number")

    selected = [
        record for record in records
        if record.discharge_date.year == year
        and record.discharge_date.month == month
    ]

    outcomes = Counter(record.outcome for record in selected)
    departments = Counter(record.department for record in selected)
    total_stay = sum(record.length_of_stay_days for record in selected)

    return {
        "period": f"{year:04d}-{month:02d}",
        "total_discharges": len(selected),
        "average_length_of_stay_days": (
            round(total_stay / len(selected), 2) if selected else 0
        ),
        "outcomes": dict(sorted(outcomes.items())),
        "department_totals": dict(sorted(departments.items())),
    }
