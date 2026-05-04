from pydantic import BaseModel
from datetime import date

class Sale(BaseModel):
    """
    Represents a sale in the system.
    """
    sale_date: date
    product_id: str
    quantity: int
    total_value: float