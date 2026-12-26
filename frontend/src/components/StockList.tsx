import type { Stock } from "../types/stock";

interface StockListProps {
  stocks: Stock[];
}

export function StockList({ stocks }: StockListProps) {
  if (stocks.length === 0) {
    return <p>Nenhuma ação cadastrada.</p>;
  }

  return (
    <table>
      <thead>
        <tr>
          <th>Ticker</th>
          <th>Nome</th>
          <th>Mercado</th>
        </tr>
      </thead>
      <tbody>
        {stocks.map((stock) => (
          <tr key={stock.id}>
            <td>{stock.ticker}</td>
            <td>{stock.name}</td>
            <td>{stock.market}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}