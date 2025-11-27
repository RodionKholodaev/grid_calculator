import React from 'react'

function ResultsTable({ orders }) {
  return (
    <table>
      <thead>
        <tr>
          <th>Уровень</th>
          <th>Цена покупки</th>
          <th>Потрачено (USDT)</th>
          <th>Куплено монет</th>
        </tr>
      </thead>
      <tbody>
        {orders.map((order) => (
          <tr key={order.level}>
            <td>{order.level}</td>
            <td>{order.buy_price}</td>
            <td>{order.spent_usdt}</td>
            <td>{order.bought_amount}</td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}

export default ResultsTable
