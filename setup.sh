#!/bin/bash

# Остановка скрипта при любой ошибке
set -e

echo "Начинаем настройку проекта"

if [ ! -d "venv" ]; then
    echo "Создание виртуального окружения"
    python3 -m venv venv
fi

source venv/bin/activate

echo "Установка зависимостей"
pip install --upgrade pip
pip install django djangorestframework pyjwt psycopg2-binary requests

echo "Запуск PostgreSQL в Docker"
docker compose up -d

echo "Применение миграций"
cd src
python3 manage.py makemigrations identity access_control business
python3 manage.py migrate

echo "Наполнение БД тестовыми данными"
python3 manage.py seed_db

echo "========================================================"
echo "Для запуска API используйте: cd src && python3 manage.py runserver"
echo "Для запуска тестов используйте: python3 test.py"
