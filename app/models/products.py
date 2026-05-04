from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from bson import ObjectId

class Product(BaseModel):
    """
    Represents a product in the system.
    """
    id: Optional[ObjectId] = Field(None, alias='_id')
    name: str
    price: float
    description: Optional[str] = None
    stock: int

    model_config = ConfigDict(
        populate_by_name = True,
        arbitrary_types_allowed = True
    )

class ProductDBModel(Product):
    def model_dump(self, by_alias=True, exclude_none=True):
        data = super().model_dump(by_alias=True, exclude_none=True)
        if self.id:
            data['_id'] = str(data['_id'])
        return data