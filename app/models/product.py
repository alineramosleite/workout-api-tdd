from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class Product(BaseModel):
    id: Optional[str] = None
    name: str
    price: float
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None
