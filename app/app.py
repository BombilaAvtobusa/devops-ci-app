"""HTTP-приложение для проверки CI-конвейера."""

from flask import Flask, jsonify


def create_app():
    """Создаёт экземпляр приложения с маршрутами состояния."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Возвращает результат проверки жизнеспособности."""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """Возвращает сведения о службе и её версии."""
        return jsonify(service="devops-ci-app", version="1.1.0-voychuk", status="running")

    return application


app = create_app()
