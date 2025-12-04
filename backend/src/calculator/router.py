from fastapi import APIRouter, HTTPException
from src.calculator.schemas import GridInput, GridOutput
from src.calculator.service import calculate_grid_strategy

router = APIRouter( # этот класс позволяет объединять эндпоинты в модули
    prefix ="/calculator", # с чего начинается путь к эндпоинтам этого модуля
    tags=["Calculator"] # теги для документации Swagger
)

@router.post("/calculate", response_model = GridOutput)
def calculate_grid(params: GridInput):
    # ручка для расчета сетки, принимает JSON, возвращает план ордеров
    try:
        result = calculate_grid_strategy(params)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail= str(e))