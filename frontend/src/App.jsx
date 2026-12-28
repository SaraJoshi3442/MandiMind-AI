
import { useState, useEffect } from 'react'
import './App.css'

function App() {

  // STATE VARIABLES
  const [selectedCommodity, setSelectedCommodity] = useState("onion")
  const [marketPrices, setMarketPrices] = useState([])
  const [loading, setLoading] = useState(false)
  const [searchTerm, setSearchTerm] = useState("")
  const [activePage, setActivePage] = useState("Overview")
  const [commodities, setCommodities] = useState([])

  const [dashboardStats, setDashboardStats] = useState({
    total_records: 0,
    total_markets: 0,
    total_commodities: 0
  })

  // FILTER MARKET DATA
  const filteredPrices = marketPrices.filter((price) =>
    price.market.toLowerCase().includes(searchTerm.toLowerCase()) ||
    price.district.toLowerCase().includes(searchTerm.toLowerCase())
  )

  // FETCH MARKET PRICES FROM BACKEND
  const fetchMarketPrices = async () => {

    setLoading(true)

    try {

      const response = await fetch(
        `http://127.0.0.1:8000/market-prices/?commodity=${selectedCommodity}`
      )

      if (!response.ok) {
        throw new Error("Failed to fetch market prices")
      }

      const data = await response.json()
      setMarketPrices(data)

    } catch (error) {

      console.error("Error fetching market prices:", error)

    } finally {

      setLoading(false)

    }
  }

  // FETCH DATA WHEN COMMODITY CHANGES
  useEffect(() => {
    fetchMarketPrices()
  }, [selectedCommodity])

  // FETCH DASHBOARD STATISTICS
  useEffect(() => {

    const fetchDashboardStats = async () => {

      try {

        const response = await fetch(
          "http://127.0.0.1:8000/analytics/dashboard-summary"
        )

        const data = await response.json()
        setDashboardStats(data)

      } catch (error) {

        console.error("Error fetching dashboard statistics:", error)

      }
    }

    fetchDashboardStats()

  }, [])

  // FETCH COMMODITY DISTRIBUTION
  useEffect(() => {

    const fetchCommodities = async () => {

      try {

        const response = await fetch(
          "http://127.0.0.1:8000/analytics/commodity-distribution"
        )

        const data = await response.json()
        setCommodities(data)

      } catch (error) {

        console.error("Error fetching commodities:", error)

      }
    }

    fetchCommodities()

  }, [])

  return (

    <div className="app-container">

      {/* SIDEBAR */}
      <aside>

        <h2>MandiMind AI</h2>

        <nav>

          <p
            className={activePage === "Overview" ? "active" : ""}
            onClick={() => setActivePage("Overview")}
          >
            Overview
          </p>

          <p
            className={activePage === "Market Prices" ? "active" : ""}
            onClick={() => setActivePage("Market Prices")}
          >
            Market Prices
          </p>

          <p
            className={activePage === "Market Comparison" ? "active" : ""}
            onClick={() => setActivePage("Market Comparison")}
          >
            Market Comparison
          </p>

          <p
            className={activePage === "Price Trends" ? "active" : ""}
            onClick={() => setActivePage("Price Trends")}
          >
            Price Trends
          </p>

          <p
            className={activePage === "Analytics" ? "active" : ""}
            onClick={() => setActivePage("Analytics")}
          >
            Analytics
          </p>

          <p
            className={activePage === "Forecasting" ? "active" : ""}
            onClick={() => setActivePage("Forecasting")}
          >
            Forecasting
          </p>

        </nav>

      </aside>

      {/* MAIN CONTENT */}
      <main>

        <h1>{activePage}</h1>

        <p>Market Intelligence Overview</p>

        {/* OVERVIEW PAGE */}
        {activePage === "Overview" && (

          <>

            {/* STATISTICS CARDS */}
            <section className="stats">

              <div className="stat-card">
                <h3>Total Records</h3>
                <h2>{dashboardStats.total_records.toLocaleString("en-IN")}</h2>
              </div>

              <div className="stat-card">
                <h3>Markets Covered</h3>
                <h2>{dashboardStats.total_markets.toLocaleString("en-IN")}</h2>
              </div>

              <div className="stat-card">
                <h3>Commodities</h3>
                <h2>{dashboardStats.total_commodities.toLocaleString("en-IN")}</h2>
              </div>

            </section>

            {/* COMMODITY DISTRIBUTION */}
            <section className="commodity-distribution">

              <h2>Commodity Distribution</h2>

              <p>
                Explore agricultural commodities across different markets.
              </p>

              <div className="commodity-chart">

                <h3>Top Commodities by Records</h3>

                {commodities.slice(0, 8).map((item) => (

                  <div className="commodity-row" key={item.commodity}>

                    <div className="commodity-info">

                      <span>{item.commodity}</span>

                      <span>
                        {item.total_records.toLocaleString("en-IN")} records
                      </span>

                    </div>

                    <div className="bar-background">

                      <div
                        className="bar-fill"
                        style={{
                          width: `${(item.total_records / commodities[0].total_records) * 100}%`,
                          height: "12px",
                          background: "linear-gradient(90deg, #174B38, #4D8B68)",
                        }}
                      ></div>

                    </div>

                  </div>

                ))}

              </div>

            </section>

          </>

        )}

        {/* MARKET PRICES PAGE */}
        {activePage === "Market Prices" && (

          <section className="market-section">

            <h2>Market Prices</h2>

            <p>
              Explore agricultural commodity prices across different markets.
            </p>

            {/* COMMODITY SELECTION */}
            <label>Select Commodity</label>

            <select
              value={selectedCommodity}
              onChange={(e) => setSelectedCommodity(e.target.value)}
            >

              {commodities.map((item) => (

                <option key={item.commodity} value={item.commodity}>
                  {item.commodity}
                </option>

              ))}

            </select>

            {/* SEARCH BOX */}
            <div className="search-box">

              <input
                type="text"
                placeholder="Search market or district..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
              />

            </div>

            {/* RECORD COUNT */}
            <p>
              Records found: {filteredPrices.length}
            </p>

            {/* MARKET PRICES TABLE */}
            <div className="table-container">

              <table>

                <thead>

                  <tr>
                    <th>Commodity</th>
                    <th>Market</th>
                    <th>District</th>
                    <th>State</th>
                    <th>Min Price</th>
                    <th>Modal Price</th>
                    <th>Max Price</th>
                  </tr>

                </thead>

                <tbody>

                  {loading ? (

                    <tr>
                      <td colSpan="7">
                        Loading market prices...
                      </td>
                    </tr>

                  ) : filteredPrices.length === 0 ? (

                    <tr>
                      <td colSpan="7">
                        No market records found.
                      </td>
                    </tr>

                  ) : (

                    filteredPrices.map((price) => (

                      <tr key={price.id}>

                        <td>{price.commodity}</td>
                        <td>{price.market}</td>
                        <td>{price.district}</td>
                        <td>{price.state}</td>
                        <td>{price.min_price}</td>
                        <td>{price.modal_price}</td>
                        <td>{price.max_price}</td>

                      </tr>

                    ))

                  )}

                </tbody>

              </table>

            </div>

          </section>

        )}

      </main>

    </div>

  )
}

export default App
