export type Market = "B3" | "US";

export interface Stock {
  id: number;
  ticker: string;
  name: string;
  market: Market;
  is_active: boolean;
  created_at: string;
}

export type StockInput = Pick<Stock, "ticker" | "name" | "market">;