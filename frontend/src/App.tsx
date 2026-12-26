import { useEffect, useState } from "react";

import { StockForm } from "./components/StockForm";
import { StockList } from "./components/StockList";
import { listStocks } from "./services/api";
import type { Stock } from "./types/stock";

function App() {
  const [stocks, setStocks] = useState<Stock[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    listStocks()
      .then(setStocks)
      .catch((err: Error) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  function handleCreated(stock: Stock) {
    setStocks((current) =>
      [...current, stock].sort((a, b) => a.ticker.localeCompare(b.ticker)),
    );
  }

  return (
    <main>
      <h1>Stock Radar</h1>
      <StockForm onCreated={handleCreated} />

      <h2>Ações monitoradas</h2>
      {loading && <p>Carregando...</p>}
      {error && <p className="error">{error}</p>}
      {!loading && !error && <StockList stocks={stocks} />}
    </main>
  );
}

export default App;