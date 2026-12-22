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
docker run -v .:/simplestore -it --name alt-dev  alt:test bash
docker start -it alt-dev bash
docker exec -it alt-dev bash 
```

## Технические требования

* MariaDB\Postgress
* Docker\DockerCompose
* FastAPI Python
* ALT Linux
* Nginx

python3.8.exe -m uv run fastapi dev .\src\simplepystore\main.py
python3.8.exe -m uv run ruff check . --fix
python3.8.exe -m uv run ruff format .
