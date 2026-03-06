# Space Agency — тестовое задание

Веб-страница по макету из Figma с реализованным слайдером изображений и управлением контентом через Django Admin.

## Используемые технологии

* Python 3.12
* Django 5.2
* MySQL (используется согласно условиям задания)
* Bootstrap 5
* Slick Slider
* django-filer
* django-admin-sortable2

## Возможности

* верстка страницы с использованием **Bootstrap 5**
* **синхронизированный слайдер изображений** (Slick Slider)
* открытие изображений в **fullscreen галерее**
* загрузка изображений через **Django Admin**
* управление изображениями через **django-filer**
* **drag & drop сортировка** слайдов (django-admin-sortable2)
* отображение **превью изображений** в админке

---

# Установка проекта

Клонировать репозиторий:

```bash
git clone git@github.com:npukojiucm/space-agency.git
cd space-agency
```

Создать виртуальное окружение:

```bash
python -m venv .venv
source .venv/bin/activate
```

Установить зависимости:

```bash
pip install -r req.pip
```

---

# Настройка окружения

В проекте используется файл `.env`.

Создайте его на основе примера:

```bash
cp .env.example .env
```

После этого откройте `.env` и укажите свои параметры подключения к базе данных.

Пример `.env`:

```env
DB_NAME=slider_project
DB_USER=django
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=3306
```

---

# Настройка базы данных

Проект использует **MySQL** (требование тестового задания).

Создайте базу данных:

```sql
CREATE DATABASE slider_project;
```

---

# Применение миграций

```bash
python manage.py migrate
```

Создание суперпользователя:

```bash
python manage.py createsuperuser
```

---

# Запуск проекта

```bash
python manage.py runserver
```

Сайт будет доступен:

```
http://127.0.0.1:8000/
```

Админка:

```
http://127.0.0.1:8000/admin
```

---

# Управление слайдером

Слайды добавляются через админку:

```
Администрирование → Slider → Слайды
```

Функциональность:

* загрузка изображений через **django-filer**
* отображение **превью изображения**
* **drag & drop сортировка** элементов
* изменение порядка отображения на сайте
