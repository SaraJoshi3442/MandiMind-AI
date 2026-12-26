
from fastapi import FastAPI, Depends

from .database import Base, engine
from .dependencies import get_db
from .models.market_price import MarketPrice
from .routers.market_prices import router as market_prices_router
from .routers.analytics import router as analytics_router

from fastapi.middleware.cors import CORSMiddleware


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="MandiMind AI",
    description="Agricultural Market Intelligence and Price Prediction Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register market prices router
app.include_router(market_prices_router)

app.include_router(analytics_router)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to MandiMind AI!",
        "status": "Backend is running successfully"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}


# Database test endpoint
@app.get("/test-db")
def test_db(db=Depends(get_db)):
    return {
        "message": "Database session provided successfully!"
    }
