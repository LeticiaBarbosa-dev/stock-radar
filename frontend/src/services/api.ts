import type { Stock, StockInput } from "../types/stock";

const API_URL = import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000";

export async function listStocks(): Promise<Stock[]> {
  const response = await fetch(`${API_URL}/stocks`);
  if (!response.ok) {
    throw new Error("Não foi possível carregar as ações.");
  }
  return response.json();
}

export async function createStock(data: StockInput): Promise<Stock> {
  const response = await fetch(`${API_URL}/stocks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });

  if (!response.ok) {
    const body = await response.json().catch(() => null);
    const detail = body?.detail;
    throw new Error(
      typeof detail === "string" ? detail : "Dados inválidos. Confira os campos.",
    );
  }
  return response.json();
}