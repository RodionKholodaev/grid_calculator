from fastapi import FastAPI
from src.calculator.router import router as calculator_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# создаем приложение
app = FastAPI(
    title = "GRIDFlow Calculator",
    description = "учебный проект для расчета торговых стратегий",
    version = "0.9"
)


# middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# подключаем роутер 
app.include_router(calculator_router)

# помогает проверить что сервис работает
@app.get("/health")
def healf_check():
    return {"status":"running", "project":"GRIDFlow"}

# делаем доступ к файлам из frontend по пути /static
app.mount("/static", StaticFiles(directory="frontend"), name="static")

# Главная страница
@app.get("/")
def read_root():
    return FileResponse("frontend/index.html")

# нужно для отладки чтобы быстро запустить 
if __name__ == "__main__":
    import uvicorn 
    uvicorn.run("src.main:app", host = "0.0.0.0", port = 8001, reload= True)