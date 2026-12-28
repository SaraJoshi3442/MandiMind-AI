from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ..dependencies import get_db
from ..models.market_price import MarketPrice

from ..schemas.market_price import MarketPriceResponse

from datetime import date

router = APIRouter(
    prefix="/market-prices",
    tags=["Market Prices"]
)

@router.get("/", response_model=list[MarketPriceResponse])
def get_market_prices(
    commodity: str = None,
    state: str = None,
    district: str = None,
    market: str = None,
    min_price: float = None,
    max_price: float = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    sort_order: str = Query("asc", pattern="^(asc|desc)$"),
    sort_by: str = Query("price", pattern="^(price|date)$"),
    start_date: str = None,
    end_date: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(MarketPrice)

    if start_date is not None:
        query = query.filter(MarketPrice.arrival_date >= start_date)

    if end_date is not None:
        query = query.filter(MarketPrice.arrival_date <= end_date)

    if min_price is not None:
        query = query.filter(MarketPrice.modal_price >= min_price)

    if max_price is not None:
        query = query.filter(MarketPrice.modal_price <= max_price)

    if commodity:
        query = query.filter(MarketPrice.commodity.ilike(f"%{commodity}%"))

    if state:
        query = query.filter(MarketPrice.state.ilike(f"%{state}%"))

    if district:
        query = query.filter(MarketPrice.district.ilike(f"%{district}%"))

    if market:
        query = query.filter(MarketPrice.market.ilike(f"%{market}%"))

    if sort_by == "date":
        query = query.order_by(MarketPrice.arrival_date.desc())
    elif sort_order == "asc":
        query = query.order_by(MarketPrice.modal_price.asc())
    elif sort_order == "desc":
        query = query.order_by(MarketPrice.modal_price.desc())

    prices = query.offset(skip).limit(limit).all()

    return prices