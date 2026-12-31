from enum import Enum
from pydantic import BaseModel

class ItemStatus(str, Enum):
    keeping = "keeping"
    returned = "returned"

class Item(BaseModel):
    id: int
    name: str
    place: str
    feature: str
    status: ItemStatus

class ItemOut(BaseModel):
    id: int
    name: str
    place: str
    status: ItemStatus

class ItemIn(BaseModel):
    name: str
    place: str
    feature: str