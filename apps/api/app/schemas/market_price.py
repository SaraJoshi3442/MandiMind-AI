from pydantic import BaseModel
from datetime import date


class MarketPriceResponse(BaseModel):
    id: int
    commodity: str
    variety: str | None
    grade: str | None
    state: str
    district: str | None
    market: str
    arrival_date: date
    min_price: float | None
    max_price: float | None
    modal_price: float

    class Config:
        from_attributes = True