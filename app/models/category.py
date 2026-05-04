from pydantic import BaseModel, Field
from typing import Optional

class Category(BaseModel):
    """
    Represents a category in the system.
    """
    id: Optional[str] = Field(None, alias='_id')
    name: str
    description: Optional[str] = None

    class Config:
        populate_by_name = True