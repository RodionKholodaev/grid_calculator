from typing import List
from pydantic import BaseModel, Field, PositiveFloat

# входные данные
class GridInput(BaseModel):
    current_price: PositiveFloat = Field(..., description= "текущая цена актива")
    deposit: PositiveFloat = Field(..., description = "сумма депозита в USDT")
    grid_levels: int = Field(..., ge=2, le=50, description = "количество ордеров (от 2 до 50)")
    grid_step_percent: float = Field(..., gt=0.1, lt=20.0, description = "шаг сетки в процентах")

# выходные данные

# структура одного ордера
class OrderItem(BaseModel):
    level: int
    buy_price: float
    spent_usdt: float
    bought_amount: float

# структура всего вывода
class GridOutput(BaseModel):
    orders: List[OrderItem]
    total_invested: float
    total_bought_amount: float
    average_entry_price: float
