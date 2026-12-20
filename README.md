# MandiMind AI 🌾

**An AI-powered agricultural market intelligence platform for data-driven mandi price analysis and forecasting.**

## 📌 Overview

MandiMind AI is a data analytics platform designed to help farmers understand agricultural market prices through historical data analysis, market comparisons, and price trends.

The project uses agricultural mandi price data to generate meaningful insights that can support better market decisions.

## 🎯 Problem Statement

Farmers often face difficulties accessing and interpreting agricultural market price information. MandiMind AI aims to simplify this process by organizing mandi data and providing analytical insights into commodity prices across different markets and regions.

## ✨ Features

- **Market Price Retrieval:** Retrieve mandi prices with filters for commodity, state, district, and market.
- **Historical Data Analysis:** Analyse historical agricultural price records.
- **Commodity Summary:** Calculate average, highest, and lowest modal prices.
- **Market Comparison:** Compare average commodity prices across different markets.
- **State Comparison:** Analyse average prices across states.
- **Price Range Analysis:** Calculate average minimum, maximum, and modal prices.
- **Historical Price Trends:** Examine changes in average prices over time.
- **Data Ingestion Pipeline:** Clean, process, and store mandi datasets in a database.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| SQLAlchemy | Database ORM |
| SQLite | Database |
| Pandas | Data cleaning and processing |
| Uvicorn | ASGI server |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
MandiMindAI/
│
├── apps/
│   └── api/
│       └── app/
│           ├── routers/
│           │   ├── analytics.py
│           │   └── market_prices.py
│           ├── models/
│           │   └── market_price.py
│           ├── schemas/
│           ├── database.py
│           ├── dependencies.py
│           └── main.py
│
├── data/
│   └── raw/
│       ├── mandi_prices.csv
│       └── historical_mandi_prices.csv
│
├── pipelines/
│   ├── ingest_mandi_data.py
│   └── ingest_historical_mandi_data.py
│
├── requirements.txt
└── README.md
```

## 📊 Dataset

The project uses agricultural mandi price datasets sourced from India's **data.gov.in** portal.

The datasets contain information such as:

- State and district
- Market
- Commodity and variety
- Grade
- Arrival date
- Minimum price
- Maximum price
- Modal price

The historical dataset currently includes Onion price records from Nagpur district, Maharashtra.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SaraJoshi3442/MandiMind-AI.git
```

### 2. Navigate to the project directory

```bash
cd MandiMindAI
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the FastAPI server

```bash
python -m uvicorn apps.api.app.main:app --reload
```

### 7. Open API documentation

Visit:

http://127.0.0.1:8000/docs

## 🔗 API Endpoints

### Market Price APIs

- `GET /market-prices` — Retrieve market price records with filters.

### Analytics APIs

- `GET /analytics/commodity-summary`
- `GET /analytics/market-comparison`
- `GET /analytics/commodity-distribution`
- `GET /analytics/state-comparison`
- `GET /analytics/price-range`
- `GET /analytics/date-trend`
- `GET /analytics/historical-summary`

These endpoints provide analytical insights into agricultural commodity prices.

## 🚀 Future Scope

- Machine learning-based agricultural price prediction.
- Interactive analytics dashboard.
- Commodity-wise price forecasting.
- Market recommendations based on historical price patterns.
- Expanded historical datasets across commodities and regions.

## 👩‍💻 Author

**Sara Joshi**

GitHub: [SaraJoshi3442](https://github.com/SaraJoshi3442)

---

*MandiMind AI — Making agricultural market data more accessible and actionable.*
