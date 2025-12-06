// Используем относительный URL для работы в Docker
const API_URL = '/calculator';

const form = document.getElementById('calculator-form');
const resultsDiv = document.getElementById('results');
const liqPriceEl = document.getElementById('liq-price');
const liqPercentEl = document.getElementById('liq-percent');
const statusEl = document.getElementById('status');
const calcBtn = document.getElementById('calc-btn');

form.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // Собираем данные из формы
    const formData = {
        current_price: parseFloat(document.getElementById('current_price').value.replace(',', '.')),
        deposit: parseFloat(document.getElementById('deposit').value.replace(',', '.')),
        grid_count: parseInt(document.getElementById('grid_count').value.replace(',', '.')),
        grid_overlap_percent: parseFloat(document.getElementById('grid_overlap_percent').value.replace(',', '.')),
        gap: parseFloat(document.getElementById('gap').value.replace(',', '.')),
        martingale: parseFloat(document.getElementById('martingale').value.replace(',', '.')),
        leverage: parseFloat(document.getElementById('leverage').value.replace(',', '.'))
    };
    
    try {
        calcBtn.disabled = true;
        statusEl.textContent = 'Расчет...';
        statusEl.className = 'status loading';
        resultsDiv.classList.add('hidden');
        
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || `HTTP ошибка: ${response.status}`);
        }
        
        const data = await response.json();
        
        // Отображаем результаты
        liqPriceEl.textContent = `$${data.liq_price.toFixed(2)}`;
        liqPercentEl.textContent = `${data.liq_percent.toFixed(2)}%`;
        
        resultsDiv.classList.remove('hidden');
        
        statusEl.textContent = 'Расчет выполнен успешно';
        statusEl.className = 'status success';
        
        setTimeout(() => {
            statusEl.textContent = '';
        }, 3000);
        
    } catch (error) {
        console.error('Ошибка при расчете:', error);
        statusEl.textContent = `Ошибка: ${error.message}`;
        statusEl.className = 'status error';
        resultsDiv.classList.add('hidden');
    } finally {
        calcBtn.disabled = false;
    }
});
