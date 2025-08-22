from flask import Flask, send_from_directory
from flask_cors import CORS
from app.extensions import db, migrate
from app.config import Config
import os


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Инициализация расширений
    db.init_app(app)
    migrate.init_app(app, db)

    # Включение CORS для всех доменов
    CORS(app)

    # Регистрация Blueprint'ов (ДО фронтенд-маршрутов!)
    from app.routes.users import users_bp
    app.register_blueprint(users_bp, url_prefix='/api')

    # Health-check эндпоинт
    @app.route('/api/health', methods=['GET'])
    def health_check():
        return {"status": "ok", "message": "Service is running"}, 200

    # --- Фронтенд маршруты (ПОСЛЕ API маршрутов) ---
    FRONTEND_DIST_DIR = os.path.join(app.root_path, '..', 'frontend')

    @app.route('/static-frontend/<path:path>')
    def serve_static_frontend(path):
        return send_from_directory(os.path.join(FRONTEND_DIST_DIR), path)

    @app.route('/favicon.ico')
    def serve_favicon():
        return send_from_directory(FRONTEND_DIST_DIR, 'favicon.ico')

    # Главный маршрут для фронтенда - ДОЛЖЕН БЫТЬ ПОСЛЕДНИМ!
    @app.route('/', defaults={'path': ''})
    @app.route('/<path:path>')
    def serve_frontend(path):
        # Если запрос начинается с /api, пропускаем его
        if path.startswith('api/'):
            return  # Пустой return позволяет Flask продолжить поиск других маршрутов
        return send_from_directory(FRONTEND_DIST_DIR, 'index.html')

    return app