import pandas as pd
import numpy as np
from src.calculator.schemas import GridInput, GridOutput, OrderItem

def calculate_grid_strategy(data: GridOutput) -> GridOutput:
    # шаг в процентах от текущей цены
    steps = np.arange(1, data.grid_levels + 1) * data.grid_step_percent

    #  цены для ордеров
    prices = data.current_price * (1- steps/100)

    # объем на ордер
    amount_per_grid = data.deposit / data.grid_levels

    df = pd.DataFrame({
        'price': prices,
        'usdt_to_spend': amount_per_grid 
    })

    df['coins_bought'] = df['usdt_to_spend'] / df['price']

    total_coins = df['coins_bought'].sum()
    total_spent = df['usdt_to_spend'].sum()
    avg_price = total_spent / total_coins if total_coins > 0 else 0

    # формирование списка ордеров
    orders_list = []
    for i, row in df.iterrows():
        orders_list.append(OrderItem(
            level = i+1,
            buy_price=round(row['price'],2),
            spent_usdt=round(row['usdt_to_spend'], 2),
            bought_amount=round(row['coins_bought'], 6)
        ))
    
    return GridOutput(
        orders = orders_list,
        total_invested=round(total_spent,2),
        total_bought_amount=round(total_coins, 6),
        average_entry_price=round(avg_price,2)
    )