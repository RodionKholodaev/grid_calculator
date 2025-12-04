from typing import List
from pydantic import BaseModel, Field, PositiveFloat

# входные данные
class GridInput(BaseModel):
    current_price: PositiveFloat = Field(..., description= "текущая цена актива")
    deposit: PositiveFloat = Field(..., description = "сумма депозита в USDT")
    grid_count: int = Field(..., ge=2, le=50, description = "количество ордеров (от 2 до 50)")
    grid_overlap_percent: float = Field(..., gt=0.1, lt=50.0, description = "процент цены который покрывает сетка (от 0.1 до 50.0)")
    gap : float = Field(..., gt=0.0, lt=20.0, description = "процент от текущей цены")
    martingale : float = Field(..., description = "коэффициент мартингейла (в процентах)")
    leverage : PositiveFloat = Field(..., description = "кредитное плечо")

# выходные данные



# структура вывода
class GridOutput(BaseModel):
    liq_price: float
    liq_percent: float


