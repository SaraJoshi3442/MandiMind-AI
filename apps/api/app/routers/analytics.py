
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from ..dependencies import get_db
from ..models.market_price import MarketPrice


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/commodity-summary")
def get_commodity_summary(
    commodity: str,
    db: Session = Depends(get_db)
):
    prices = db.query(MarketPrice).filter(
        MarketPrice.commodity.ilike(commodity)
    ).all()

    if not prices:
        return {"message": "No records found for this commodity"}

    average_price = db.query(
        func.avg(MarketPrice.modal_price)
    ).filter(
        MarketPrice.commodity.ilike(commodity)
    ).scalar()

    highest_price = max(price.modal_price for price in prices)
    lowest_price = min(price.modal_price for price in prices)

    total_markets = len(set(price.market for price in prices))

    return {
        "commodity": commodity,
        "average_modal_price": round(average_price, 2),
        "highest_modal_price": highest_price,
        "lowest_modal_price": lowest_price,
        "total_records": len(prices),
        "total_markets": total_markets
    }

@router.get("/market-comparison")
def get_market_comparison(
    commodity: str,
    state: str = None,
    district: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(
        MarketPrice.market,
        func.avg(MarketPrice.modal_price).label("average_price")
    ).filter(
        MarketPrice.commodity.ilike(commodity)
    )

    if state:
        query = query.filter(
            MarketPrice.state.ilike(state)
        )

    if district:
        query = query.filter(
            MarketPrice.district.ilike(district)
        )

    results = query.group_by(
        MarketPrice.market
    ).order_by(
        func.avg(MarketPrice.modal_price).desc()
    ).all()

    return [
        {
            "market": market,
            "average_modal_price": round(average_price, 2)
        }
        for market, average_price in results
    ]

@router.get("/commodity-distribution")
def get_commodity_distribution(
    db: Session = Depends(get_db)
):
    results = db.query(
        MarketPrice.commodity,
        func.count(MarketPrice.id).label("total_records")
    ).group_by(
        MarketPrice.commodity
    ).order_by(
        func.count(MarketPrice.id).desc()
    ).all()

    return [
        {
            "commodity": commodity,
            "total_records": total_records
        }
        for commodity, total_records in results
    ]

@router.get("/state-comparison")
def get_state_comparison(
    commodity: str,
    db: Session = Depends(get_db)
):
    results = db.query(
        MarketPrice.state,
        func.avg(MarketPrice.modal_price).label("average_price")
    ).filter(
        MarketPrice.commodity.ilike(commodity)
    ).group_by(
        MarketPrice.state
    ).order_by(
        func.avg(MarketPrice.modal_price).desc()
    ).all()

    return [
        {
            "state": state,
            "average_modal_price": round(average_price, 2)
        }
        for state, average_price in results
    ]

@router.get("/price-range")
def get_price_range(
    commodity: str,
    state: str = None,
    district: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(
        func.avg(MarketPrice.min_price),
        func.avg(MarketPrice.max_price),
        func.avg(MarketPrice.modal_price),
        func.count(MarketPrice.id)
    ).filter(
        MarketPrice.commodity.ilike(commodity)
    )

    if state:
        query = query.filter(MarketPrice.state.ilike(state))

    if district:
        query = query.filter(MarketPrice.district.ilike(district))

    results = query.first()

    return {
        "commodity": commodity,
        "average_min_price": round(results[0], 2) if results[0] is not None else None,
        "average_max_price": round(results[1], 2) if results[1] is not None else None,
        "average_modal_price": round(results[2], 2) if results[2] is not None else None,
        "total_records": results[3]
    }

@router.get("/date-trend")
def get_date_trend(
    commodity: str,
    state: str = None,
    district: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(
        MarketPrice.arrival_date,
        func.avg(MarketPrice.modal_price).label("average_price")
    ).filter(
        MarketPrice.commodity.ilike(commodity)
    )

    if state:
        query = query.filter(
            MarketPrice.state.ilike(state)
        )

    if district:
        query = query.filter(
            MarketPrice.district.ilike(district)
        )

    results = query.group_by(
        MarketPrice.arrival_date
    ).order_by(
        MarketPrice.arrival_date.asc()
    ).all()

    return [
        {
            "date": str(arrival_date),
            "average_modal_price": round(average_price, 2)
        }
        for arrival_date, average_price in results
    ]

@router.get("/historical-summary")
def get_historical_summary(
    commodity: str,
    state: str = None,
    district: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(MarketPrice).filter(
        MarketPrice.commodity.ilike(commodity)
    )

    if state:
        query = query.filter(MarketPrice.state.ilike(state))

    if district:
        query = query.filter(MarketPrice.district.ilike(district))

    records = query.all()

    if not records:
        return {"message": "No historical records found"}

    prices = [record.modal_price for record in records]

    return {
        "commodity": commodity,
        "total_records": len(records),
        "average_price": round(sum(prices) / len(prices), 2),
        "highest_price": max(prices),
        "lowest_price": min(prices)
    }


@router.get("/dashboard-summary")
def get_dashboard_summary(
    db: Session = Depends(get_db)
):
    total_records = db.query(
        func.count(MarketPrice.id)
    ).scalar()

    total_markets = db.query(
        func.count(func.distinct(MarketPrice.market))
    ).scalar()

    total_commodities = db.query(
        func.count(func.distinct(MarketPrice.commodity))
    ).scalar()

    return {
        "total_records": total_records,
        "total_markets": total_markets,
        "total_commodities": total_commodities
    }
