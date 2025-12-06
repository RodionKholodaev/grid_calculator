FROM python:3.11-slim

WORKDIR /app

# Копируем pyproject.toml и создаем минимальную структуру для установки
COPY requirements.txt .
COPY backend/ ./backend/
COPY frontend/ ./frontend/

# Устанавливаем проект в editable режиме
RUN pip install -r requirements.txt

# Устанавливаем переменную окружения для Python (говорю из какой дирректории нужно начинать поиск модулей)
ENV PYTHONPATH=/app/backend

# Открываем порт 80 (говорим что контейнер будет слушать этот порт)
EXPOSE 80

# Запускаем приложение (команда которая будет выполняться при старте контейнера)
CMD ["uvicorn", "backend.src.main:app", "--host", "0.0.0.0", "--port", "80"]
