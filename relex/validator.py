"""
CIR validation module using pydantic and CIR JSON schema
"""
from pydantic import BaseModel, ValidationError, Field, root_validator
from typing import Optional, Dict, Any

class Metric(BaseModel):
    expr: str
    unit: str
    labels: Dict[str, str]

class Threshold(BaseModel):
    op: str
    value: float
    percentile: Optional[float] = None

class Window(BaseModel):
    duration: int
    rollup: str

class Budget(BaseModel):
    error_budget: float
    alert_burn_rate: float

class CIR(BaseModel):
    name: str
    metric: Metric
    threshold: Threshold
    window: Window
    budget: Budget
    meta: Dict[str, Any]

    @root_validator
    def check_types(cls, values):
        # Add any cross-field validation here if needed
        return values

from typing import Optional

def validate_cir(cir: dict) -> Optional[dict]:
    try:
        validated = CIR(**cir)
        return validated.dict()
    except ValidationError:
        return None
