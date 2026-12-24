
import { useState, useEffect } from 'react'
import './App.css'

function App() {

  const [selectedCommodity, setSelectedCommodity] = useState("onion")
  const [marketPrices, setMarketPrices] = useState([])
  const [loading, setLoading] = useState(false)
  const [searchTerm, setSearchTerm] = useState("")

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


  return (

    <div className="app-container">

      {/* SIDEBAR */}
      <aside>

        <h2>MandiMind AI</h2>

        <nav>
          <p className="active">Overview</p>
          <p>Market Prices</p>
          <p>Market Comparison</p>
          <p>Price Trends</p>
          <p>Analytics</p>
          <p>Forecasting</p>
        </nav>

      </aside>


      {/* MAIN DASHBOARD */}
      <main>

        <h1>Dashboard</h1>

        <p>Market Intelligence Overview</p>


        {/* STATISTICS CARDS */}
        <section className="stats">

          <div className="stat-card">
            <h3>Total Records</h3>
            <h2>14,211</h2>
          </div>

          <div className="stat-card">
            <h3>Markets Covered</h3>
            <h2>--</h2>
          </div>

          <div className="stat-card">
            <h3>Commodities</h3>
            <h2>--</h2>
          </div>

          <div className="stat-card">
            <h3>States Covered</h3>
            <h2>--</h2>
          </div>

        </section>

        {/* MARKET OVERVIEW SECTION */}
        <section className="market-overview">

          <h2>Market Overview</h2>

          <p>
            Get insights into market trends and price fluctuations.
          </p>

          <label htmlFor="commodity">
            Select Commodity:
          </label>

          <select
            id="commodity"
            value={selectedCommodity}
            onChange={(e) => setSelectedCommodity(e.target.value)}
          >

            <option value="rice">Rice</option>
            <option value="maize">Maize</option>
            <option value="sugarcane">Sugarcane</option>
            <option value="cotton">Cotton</option>
            <option value="onion">Onion</option>
            <option value="tomato">Tomato</option>
            <option value="potato">Potato</option>
            <option value="wheat">Wheat</option>
            <option value="soybean">Soybean</option>

          </select>

          <div className="search-box">

              <input
                type="text"
                placeholder="Search market or district..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
               />

          </div>

          <p>
            Selected Commodity: {
              selectedCommodity.charAt(0).toUpperCase() + selectedCommodity.slice(1)
            }
          </p>

          <p>
            Records fetched: {marketPrices.length}
          </p>

        </section>


        {/* MARKET PRICES TABLE */}
        <section className="market-section">

          <h2>Market Prices</h2>

          <p>
            Explore agricultural commodity prices across different markets.
          </p>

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
                  <td colSpan="7">Loading market prices...</td>
                </tr>

              ) : marketPrices.length === 0 ? (

                <tr>
                  <td colSpan="7">No market records found.</td>
                </tr>

              ) : (

                marketPrices.map((price) => (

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

        </section>

      </main>

    </div>

  )

}

export default App
