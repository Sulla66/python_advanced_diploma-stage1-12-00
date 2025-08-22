FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем бэкенд
COPY app/ app/
# Копируем собранный фронтенд в папку внутри контейнера
COPY frontend/ frontend/

RUN mkdir -p app/static/uploads # Папка для загрузок медиа через API

EXPOSE 5000

CMD ["flask", "run", "--host=0.0.0.0", "--port=5000"]