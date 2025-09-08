# Тестовое задание к вакансии https://career.habr.com/vacancies/1000119444

Каталог исполнителей, их альбомов и песен с API на Django Rest Framework.

---

## Требования

- Docker и Docker Compose

---

## Запуск проекта

1. Склонируйте репозиторий


git clone https://github.com/yourusername/artist-albums-api.git

cd artist-albums-api

2. Запустите проект через Docker Compose

docker-compose up --build

3. Подождите, пока контейнеры запустятся. Приложение будет доступно по адресу:
http://localhost:8000/


## API и Swagger Swagger UI с документацией и возможностью тестировать API доступен по адресу:
http://localhost:8000/swagger/

Логин и пароль суперпользователя
admin
admin



## Пошаговый запуск проекта через Docker Compose
Предварительные требования

Установлен Docker (https://docs.docker.com/get-docker/)

Установлен Docker Compose


# Шаг 1. Собираем контейнеры и запускаем их

В терминале, в корне проекта (где лежит docker-compose.yml), выполни команду:

docker-compose up --build


 

# Шаг 2. Применяем миграции (создание таблиц в базе)

В новом терминале (оставляя контейнеры запущенными) выполни команду:

docker-compose exec web python manage.py migrate


# Шаг 3. Создаем суперпользователя (для доступа к админке и API)

В том же терминале выполни:

docker-compose exec web python manage.py createsuperuser


Введи логин, email и пароль по подсказкам.

# Шаг 4. Проверяем работу

Открой браузер и перейди по адресу:

http://localhost:8000/swagger/


В Swagger UI нажми кнопку Authorize, введи логин и пароль суперпользователя.
