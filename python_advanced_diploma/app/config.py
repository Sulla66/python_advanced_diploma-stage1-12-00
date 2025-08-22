import os
from dotenv import load_dotenv

load_dotenv()  # Загружаем переменные окружения из .env файла

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///app.db'  # Fallback на SQLite для простоты
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

# Выбор конфигурации в зависимости от среды
if os.environ.get('FLASK_ENV') == 'production':
    config = ProductionConfig
else:
    config = DevelopmentConfig