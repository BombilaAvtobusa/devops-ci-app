# devops-ci-app

Практическая работа № 10. Flask, pytest, Docker и GitHub Container Registry.

Конвейер выполняет Pylint, pytest, сборку образа и smoke-test.
Публикация в `ghcr.io/bombilaavtobusa/devops-ci-app` выполняется при push в `main`.
Маршрут `/health` проверяет доступность приложения.
