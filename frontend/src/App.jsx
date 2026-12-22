
import './App.css'

function App() {

  return (
    <div className="app-container">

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

      <main>
        <h1>Dashboard</h1>
        <p>Market Intelligence Overview</p>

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

        <section className="market-section">
          <h2>Market Prices</h2>
           <p>Explore agricultural commodity prices across different markets.</p>
           </section>

      </main>

    </div>
  )

}

export default App