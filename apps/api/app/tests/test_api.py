
import pytest
from fastapi.testclient import TestClient

from apps.api.app.main import app
from apps.api.app.database import SessionLocal
from apps.api.app.models.market_price import MarketPrice


client = TestClient(app)


# HELPER: Get an available commodity from the database
def get_test_commodity():
    db = SessionLocal()

    try:
        result = db.query(MarketPrice.commodity).filter(
            MarketPrice.commodity.isnot(None)
        ).first()

        return result[0] if result else None

    finally:
        db.close()


# TEST 1: Health check
def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


# TEST 2: Database connectivity
def test_database_endpoint():
    response = client.get("/test-db")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Database session provided successfully!"
    }


# TEST 3: Market prices retrieval
def test_market_prices_endpoint():
    response = client.get("/market-prices/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# TEST 4: Pagination
def test_market_prices_pagination():
    response = client.get("/market-prices/?skip=0&limit=5")

    assert response.status_code == 200
    assert len(response.json()) <= 5


# TEST 5: Commodity filtering
def test_market_prices_filter():
    commodity = get_test_commodity()

    if commodity is None:
        pytest.skip("No commodity available in database")

    response = client.get(
        "/market-prices/",
        params={"commodity": commodity}
    )

    assert response.status_code == 200

    for record in response.json():
        assert commodity.lower() in record["commodity"].lower()


# TEST 6: Commodity summary
def test_commodity_summary():
    commodity = get_test_commodity()

    if commodity is None:
        pytest.skip("No commodity available in database")

    response = client.get(
        "/analytics/commodity-summary",
        params={"commodity": commodity}
    )

    assert response.status_code == 200
    assert "total_records" in response.json()


# TEST 7: Market comparison
def test_market_comparison():
    commodity = get_test_commodity()

    if commodity is None:
        pytest.skip("No commodity available in database")

    response = client.get(
        "/analytics/market-comparison",
        params={"commodity": commodity}
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# TEST 8: Commodity distribution
def test_commodity_distribution():
    response = client.get("/analytics/commodity-distribution")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# TEST 9: State comparison
def test_state_comparison():
    commodity = get_test_commodity()

    if commodity is None:
        pytest.skip("No commodity available in database")

    response = client.get(
        "/analytics/state-comparison",
        params={"commodity": commodity}
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# TEST 10: Price range
def test_price_range():
    commodity = get_test_commodity()

    if commodity is None:
        pytest.skip("No commodity available in database")

    response = client.get(
        "/analytics/price-range",
        params={"commodity": commodity}
    )

    assert response.status_code == 200
    assert "total_records" in response.json()


# TEST 11: Date trend
def test_date_trend():
    commodity = get_test_commodity()

    if commodity is None:
        pytest.skip("No commodity available in database")

    response = client.get(
        "/analytics/date-trend",
        params={"commodity": commodity}
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# TEST 12: Historical summary
def test_historical_summary():
    commodity = get_test_commodity()

    if commodity is None:
        pytest.skip("No commodity available in database")

    response = client.get(
        "/analytics/historical-summary",
        params={"commodity": commodity}
    )

    assert response.status_code == 200
    assert "total_records" in response.json()
