"""Data model for a hospital discharge record."""
from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class Discharge:
    discharge_id: str
    patient_reference: str
    department: str
    discharge_date: date
    length_of_stay_days: int
    outcome: str = "Discharged"

    def __post_init__(self):
        if not self.discharge_id.strip():
            raise ValueError("Discharge ID is required")
        if not self.patient_reference.strip():
            raise ValueError("Patient reference is required")
        if not self.department.strip():
            raise ValueError("Department is required")
        if self.length_of_stay_days < 0:
            raise ValueError("Length of stay cannot be negative")
