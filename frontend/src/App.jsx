import React, { useState } from 'react'
import ResultsTable from './components/ResultsTable'

function App() {
  // Состояние для формы
  const [formData, setFormData] = useState({
    current_price: 100,
    deposit: 1000,
    grid_levels: 10,
    grid_step_percent: 1.0
  })

  // Состояние для результата и ошибок
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)
    setResult(null)

    try {
      const response = await fetch('http://127.0.0.1:8000/calculator/calculate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            // Приводим типы, так как input дает строки
            current_price: parseFloat(formData.current_price),
            deposit: parseFloat(formData.deposit),
            grid_levels: parseInt(formData.grid_levels),
            grid_step_percent: parseFloat(formData.grid_step_percent)
        }),
      })

      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(JSON.stringify(errorData))
      }

      const data = await response.json()
      setResult(data)
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div>
      <h1>🤖 Grid Bot Calculator</h1>
      
      <div className="card">
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Текущая цена (USDT)</label>
            <input type="number" name="current_price" value={formData.current_price} onChange={handleChange} step="0.01" required />
          </div>
          <div className="form-group">
            <label>Депозит (USDT)</label>
            <input type="number" name="deposit" value={formData.deposit} onChange={handleChange} step="1" required />
          </div>
          <div className="form-group">
            <label>Количество уровней (2-50)</label>
            <input type="number" name="grid_levels" value={formData.grid_levels} onChange={handleChange} min="2" max="50" required />
          </div>
          <div className="form-group">
            <label>Шаг сетки (%)</label>
            <input type="number" name="grid_step_percent" value={formData.grid_step_percent} onChange={handleChange} step="0.1" required />
          </div>
          <button type="submit">Рассчитать стратегию</button>
        </form>
      </div>

      {error && <div style={{color: 'red', textAlign: 'center'}}>{error}</div>}

      {result && (
        <div className="card">
            <div className="summary">
                <span>Всего инвестировано: {result.total_invested} USDT</span>
                <span>Куплено монет: {result.total_bought_amount}</span>
                <span>Средняя цена входа: {result.average_entry_price}</span>
            </div>
            <ResultsTable orders={result.orders} />
        </div>
      )}
    </div>
  )
}

export default App
