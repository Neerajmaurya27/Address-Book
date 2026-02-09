from pydantic import BaseModel, Field

class AddressCreate(BaseModel):
    name: str = Field(..., min_length=2)
    street: str
    city: str
    latitude: float
    longitude: float

class AddressUpdate(BaseModel):
    name: str | None = None
    street: str | None = None
    city: str | None = None
    latitude: float | None = None
    longitude: float | None = None

class AddressOut(BaseModel):
    id: int
    name: str
    street: str
    city: str
    latitude: float
    longitude: float

    class Config:
        from_attributes = True
