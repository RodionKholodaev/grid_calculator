from fastapi import FastAPI
from src.calculator.router import router as calculator_router
from fastapi.middleware.cors import CORSMiddleware
# создаем приложение
app = FastAPI(
    title = "GRIDFlow Calculator",
    description = "учебный проект для расчета торговых стратегий",
    version = "0.9"
)

# подключаем роутер 
app.include_router(calculator_router)

# middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_headers=["*"],
)

@app.get("/")
def healf_check():
    return {"status":"running", "project":"GRIDFlow"}

# нужно для отладки. чтобы быстро запустить TODO: нужно сделать папку src
if __name__ == "__main__":
    import uvicorn 
    uvicorn.run("src.main:app", host = "0.0.0.0", port = 8000, reload= True)