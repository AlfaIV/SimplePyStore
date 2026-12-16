# Демонстрационный проект на FastAPI Python

## Скрипты запуска

Запуск линтера:

```bash
uv run ruff check .
```

Запуск проверки типизации(как бы это не было странно для питона):

```bash
uv run mypy .
```

Сбока образа Docker и запуск его

```bash
docker build -t alt:test -f .\docker\PyService.dockerfile . 
docker run -it --name alt-dev  alt:test bash
```

## Технические требования

* MariaDB\Postgress
* Docker\DockerCompose
* FastAPI Python
* ALT Linux
* Nginx