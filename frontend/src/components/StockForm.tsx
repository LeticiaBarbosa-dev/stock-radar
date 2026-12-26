import { useState, type FormEvent } from "react";

import { createStock } from "../services/api";
import type { Market, Stock } from "../types/stock";

interface StockFormProps {
  onCreated: (stock: Stock) => void;
}

export function StockForm({ onCreated }: StockFormProps) {
  const [ticker, setTicker] = useState("");
  const [name, setName] = useState("");
  const [market, setMarket] = useState<Market>("B3");
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setSubmitting(true);
    setError(null);

    try {
      const stock = await createStock({ ticker, name, market });
      onCreated(stock);
      setTicker("");
      setName("");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Erro inesperado.");
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <form onSubmit={handleSubmit}>
      <h2>Cadastrar ação</h2>

      <label>
        Ticker
        <input
          value={ticker}
          onChange={(e) => setTicker(e.target.value)}
          placeholder="PETR4"
          maxLength={20}
          required
        />
      </label>

      <label>
        Nome
        <input
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="Petrobras PN"
          maxLength={150}
          required
        />
      </label>

      <label>
        Mercado
        <select value={market} onChange={(e) => setMarket(e.target.value as Market)}>
          <option value="B3">B3</option>
          <option value="US">EUA</option>
        </select>
      </label>

      <button type="submit" disabled={submitting}>
        {submitting ? "Salvando..." : "Cadastrar"}
      </button>

      {error && <p className="error">{error}</p>}
    </form>
  );
}