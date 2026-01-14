# 🛍️ Отчет по проекту "Каталог Товаров"

## 📋 Описание проекта

Веб-приложение для каталога товаров с REST API на FastAPI и адаптивным фронтендом. Проект включает серверную часть на Python с базой данных SQLite и клиентскую часть на HTML/CSS/JavaScript.

## 🚀 Технологии

**Backend:**
- Python 3.x
- FastAPI - современный веб-фреймворк для создания API
- SQLAlchemy - ORM для работы с базой данных
- Alembic - инструмент для миграций БД
- SQLite3 - реляционная база данных
- Uvicorn - ASGI сервер

**Frontend:**
- HTML5
- CSS3 (адаптивный дизайн с кровавой цветовой схемой)
- Vanilla JavaScript
- Fetch API для HTTP запросов

## 📁 Структура проекта

```
project/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py           # Основное приложение FastAPI
│   │   ├── models.py         # Модели SQLAlchemy
│   │   └── database.py       # Настройки подключения к БД
│   ├── migrations/           # Миграции Alembic
│   │   ├── versions/         # Файлы миграций
│   │   ├── env.py           # Конфигурация Alembic
│   │   └── script.py.mako   # Шаблон миграций
│   ├── uploads/ # Файлы с загруженными изображениями
│   ├── alembic.ini          # Конфигурация Alembic
│   ├── requirements.txt     # Python зависимости
│   ├── .env                 # Переменные окружения
│   └── products.db          # База данных SQLite
├── frontend/
│   ├── index.html           # Главная страница
│   ├── styles.css           # Стили
│   └── script.js            # Логика фронтенда
├── images_homework/         # Скриншоты для отчета
├── .gitignore
└── README.md
```

![Структура проекта](images_homework/project_structure.jpg)

## 🔧 Установка и запуск

### Шаг 1: Создание виртуального окружения

```cmd
cd backend
python -m venv .venv
.venv\Scripts\activate
```

### Шаг 2: Установка зависимостей

```cmd
pip install -r requirements.txt
```

**Зависимости (requirements.txt):**
```
fastapi==0.109.0
uvicorn==0.27.0
sqlalchemy==2.0.25
alembic==1.13.1
python-dotenv==1.0.0
```

### Шаг 3: Инициализация миграций

```cmd
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

![Миграции](images_homework/migrations.jpg)

### Шаг 4: Запуск сервера

```cmd
uvicorn app.main:app --reload
```

Сервер запустится на `http://127.0.0.1:8000`

### Шаг 5: Инициализация тестовых данных

Откройте в браузере: `http://127.0.0.1:8000/init-data`

### Шаг 6: Запуск фронтенда

Откройте файл `frontend/index.html` в браузере.

## 🗄️ База данных

### Схема базы данных

Проект использует SQLite3 с тремя связанными таблицами:

#### 1. Таблица `categories` (Категории)

| Поле | Тип | Описание |
|------|-----|----------|
| id | INTEGER | PRIMARY KEY, автоинкремент |
| name | VARCHAR(100) | Название категории |
| description | TEXT | Описание категории |

#### 2. Таблица `products` (Товары)

| Поле | Тип | Описание |
|------|-----|----------|
| id | INTEGER | PRIMARY KEY, автоинкремент |
| name | VARCHAR(200) | Название товара |
| description | TEXT | Описание товара |
| price | FLOAT | Цена товара |
| image_url | VARCHAR(500) | URL изображения |
| category_id | INTEGER | FOREIGN KEY → categories.id |

#### 3. Таблица `reviews` (Отзывы)

| Поле | Тип | Описание |
|------|-----|----------|
| id | INTEGER | PRIMARY KEY, автоинкремент |
| product_id | INTEGER | FOREIGN KEY → products.id |
| author | VARCHAR(100) | Имя автора отзыва |
| rating | INTEGER | Оценка (1-5) |
| comment | TEXT | Текст отзыва |

### Связи между таблицами

```
categories (1) ──< (N) products (1) ──< (N) reviews
```

- **One-to-Many**: Одна категория → много товаров
- **One-to-Many**: Один товар → много отзывов


## 📡 API Endpoints

### 1. GET `/`

Корневой маршрут, возвращает информацию о API.

**Ответ:**
```json
{
  "message": "Product Catalog API"
}
```

### 2. GET `/products/all`

Получить список всех товаров с основной информацией.

**Ответ:**
```json
{
  "products": [
    {
      "id": 1,
      "name": "Смартфон 67",
      "description": "Мощный смартфон с отличной камерой",
      "price": 29999.99,
      "image_url": "https://...",
      "category": {
        "id": 1,
        "name": "Электроника"
      },
      "reviews_count": 2
    }
  ]
}
```

**Как работает запрос:**

1. Клиент (фронтенд) отправляет GET запрос на `/products/all`
2. FastAPI принимает запрос и вызывает функцию `get_all_products()`
3. Функция через SQLAlchemy выполняет запрос к БД: `db.query(models.Product).all()`
4. SQLAlchemy генерирует SQL: `SELECT * FROM products`
5. Для каждого товара подгружаются связанные данные:
   - Категория через `product.category` (JOIN с таблицей categories)
   - Количество отзывов через `len(product.reviews)` (COUNT из таблицы reviews)
6. Данные сериализуются в JSON формат
7. FastAPI отправляет JSON ответ клиенту
8. JavaScript на фронтенде получает данные и создает карточки товаров

### 3. GET `/products/get/{id}`

Получить детальную информацию о товаре по ID, включая все отзывы.

**Параметры:**
- `id` (path parameter) - ID товара

**Пример запроса:**
```
GET /products/get/1
```

**Ответ:**
```json
{
  "id": 1,
  "name": "Смартфон 67",
  "description": "Мощный смартфон с отличной камерой",
  "price": 29999.99,
  "image_url": "https://...",
  "category": {
    "id": 1,
    "name": "Электроника",
    "description": "Электронные устройства"
  },
  "reviews": [
    {
      "id": 1,
      "author": "Иван",
      "rating": 5,
      "comment": "Отличный телефон!"
    },
    {
      "id": 2,
      "author": "Мария",
      "rating": 4,
      "comment": "Хорошо, но дорого"
    }
  ]
}
```

**Как работает запрос:**

1. Пользователь кликает на карточку товара на фронтенде
2. JavaScript вызывает функцию `showProductDetails(productId)`
3. Отправляется GET запрос на `/products/get/{id}`
4. FastAPI принимает запрос с параметром `id`
5. Выполняется запрос к БД: `db.query(models.Product).filter(models.Product.id == id).first()`
6. SQLAlchemy генерирует SQL: `SELECT * FROM products WHERE id = ?`
7. Если товар не найден - возвращается HTTP 404 ошибка
8. Если найден - подгружаются связанные данные:
   - Категория через relationship
   - Все отзывы через relationship (JOIN с таблицей reviews)
9. Данные формируются в JSON и отправляются клиенту
10. Фронтенд открывает модальное окно с деталями товара

### 4. GET `/init-data`

Инициализация/обновление тестовых данных в базе.

**Ответ:**
```json
{
  "message": "Data refreshed successfully",
  "products_count": 6
}
```

**Как работает запрос:**

1. Пользователь открывает URL `/init-data` в браузере
2. FastAPI вызывает функцию `init_sample_data()`
3. Удаляются все существующие данные:
   - `db.query(models.Review).delete()` - удаление отзывов
   - `db.query(models.Product).delete()` - удаление товаров
   - `db.query(models.Category).delete()` - удаление категорий
4. Создаются новые данные:
   - 3 категории (Электроника, Одежда, Книги)
   - 6 товаров с привязкой к категориям
   - 3 отзыва с привязкой к товарам
5. Все изменения сохраняются через `db.commit()`
6. Возвращается сообщение об успехе

### 5. POST `/upload-image/`

Загрузка изображения на сервер.

**Параметры:**
- `file` (form-data) - файл изображения

**Ответ:**
```json
{
  "image_url": "http://127.0.0.1:8000/uploads/image_abc123.jpg",
  "filename": "image_abc123.jpg"
}
```

**Как работает запрос:**

1. Клиент отправляет POST запрос с файлом в form-data
2. FastAPI принимает файл через `UploadFile`
3. Проверяется тип файла (должен быть image/*)
4. Генерируется уникальное имя файла с помощью `os.urandom()`
5. Файл сохраняется в папку `uploads/`
6. Возвращается URL для доступа к изображению

### 6. PUT `/products/update-image/{product_id}`

Обновление URL изображения для товара.

**Параметры:**
- `product_id` (path) - ID товара
- `image_url` (query) - новый URL изображения

**Пример запроса:**
```
PUT /products/update-image/1?image_url=http://127.0.0.1:8000/uploads/new.jpg
```

**Ответ:**
```json
{
  "message": "Image updated",
  "product_id": 1,
  "image_url": "http://127.0.0.1:8000/uploads/new.jpg"
}
```

**Как работает запрос:**

1. Клиент отправляет PUT запрос с ID товара и новым URL
2. FastAPI находит товар в БД по ID
3. Обновляет поле `image_url`
4. Сохраняет изменения через `db.commit()`
5. Возвращает подтверждение

![Swagger документация](images_homework/swagger.jpg)

## 💻 Код приложения

### Основной файл приложения (main.py)

Файл содержит все маршруты API и бизнес-логику:

- Инициализация FastAPI приложения
- Настройка CORS для работы с фронтендом
- Подключение статических файлов (uploads)
- Определение всех API endpoints
- Работа с базой данных через SQLAlchemy


### Модели базы данных (models.py)

Файл содержит SQLAlchemy модели для трех таблиц:

**Category** - модель категории товаров
- Поля: id, name, description
- Relationship: products (One-to-Many)

**Product** - модель товара
- Поля: id, name, description, price, image_url, category_id
- Relationships: category (Many-to-One), reviews (One-to-Many)

**Review** - модель отзыва
- Поля: id, product_id, author, rating, comment
- Relationship: product (Many-to-One)


## 🔄 Миграции Alembic

Проект использует Alembic для управления версиями схемы базы данных.

### Процесс работы с миграциями:

1. **Определение моделей** - в `models.py` описываются классы SQLAlchemy
2. **Автогенерация миграции** - Alembic сравнивает модели с текущей схемой БД
3. **Создание файла миграции** - генерируется Python файл в `migrations/versions/`
4. **Применение миграции** - выполняется функция `upgrade()` из файла
5. **Версионирование** - Alembic отслеживает версии в таблице `alembic_version`

### Команды для работы с миграциями:

```cmd
# Создание новой миграции
alembic revision --autogenerate -m "Описание изменений"

# Применение миграций
alembic upgrade head

# Откат последней миграции
alembic downgrade -1

# Просмотр истории
alembic history
```

![Миграции Alembic](images_homework/migrations.jpg)

## 🎨 Фронтенд

### Главная страница

Адаптивная сетка товаров с карточками в кровавой цветовой гамме:

- **Цветовая схема**: оттенки красного (#8B0000, #DC143C, #CD5C5C, #FFE4E1)
- **Адаптивный дизайн**: работает на всех устройствах (desktop, tablet, mobile)
- **Grid Layout**: автоматическое размещение карточек
- **Hover эффекты**: плавные анимации при наведении
- **Responsive images**: изображения адаптируются под размер карточки

![Главная страница](images_homework/main_page.jpg)

### Модальное окно товара

При клике на карточку открывается модальное окно с детальной информацией:

- Полное изображение товара
- Подробное описание
- Цена
- Категория
- Список всех отзывов с рейтингами
- Кнопка закрытия

![Модальное окно](images_homework/modal.jpg)

### Адаптивность

Дизайн адаптируется под разные размеры экранов:

**Desktop (> 768px):**
- Сетка 3-4 колонки
- Полноразмерные карточки
- Большие изображения

**Tablet (480px - 768px):**
- Сетка 2 колонки
- Средние карточки

**Mobile (< 480px):**
- Сетка 1 колонка
- Компактные карточки
- Оптимизированные изображения

## Скриншоты работы приложения

### 1. Swagger UI - Интерактивная документация API

FastAPI автоматически генерирует интерактивную документацию на `/docs`:

![Swagger UI](images_homework/swagger.jpg)

### 2. База данных SQLite

Просмотр таблиц и данных через SQLite Viewer:

![База данных](images_homework/database.jpg)

### 3. Структура проекта

Полная структура файлов и папок:

![Структура проекта](images_homework/project_structure.jpg)

## 🔐 Безопасность и настройки

### CORS (Cross-Origin Resource Sharing)

Настроен для разработки с разрешением всех источников:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Для продакшена рекомендуется ограничить:**
```python
allow_origins=["https://yourdomain.com"]
```

### Переменные окружения (.env)

```
DATABASE_URL=sqlite:///./products.db
```

## 📊 Результаты работы

### Реализованный функционал:

✅ REST API на FastAPI с 6 endpoints
✅ База данных SQLite с 3 связанными таблицами
✅ Миграции через Alembic
✅ Адаптивный фронтенд с кровавой цветовой схемой
✅ Модальные окна для детального просмотра
✅ Загрузка изображений на сервер
✅ CORS для работы фронтенда с API
✅ Автоматическая документация Swagger
✅ Обработка ошибок (404, валидация)

### Технические характеристики:

- **Маршруты API**: 6 endpoints
- **Таблицы БД**: 3 (categories, products, reviews)
- **Связи**: 2 One-to-Many relationships
- **Тестовые данные**: 3 категории, 6 товаров, 3 отзыва
- **Адаптивность**: 3 breakpoints (mobile, tablet, desktop)


## 📝 Выводы

Проект успешно реализован с использованием современного стека технологий. Создано полнофункциональное веб-приложение с разделением на backend и frontend, реляционной базой данных и системой миграций. Все требования выполнены:

- ✅ Серверная часть на Python FastAPI
- ✅ База данных SQLite3 со связанными таблицами
- ✅ Миграции через Alembic
- ✅ REST API с маршрутами `/products/all` и `/products/get/{id}`
- ✅ Фронтенд на HTML/CSS/JS с запросами к серверу
- ✅ Адаптивный дизайн в кровавой цветовой гамме
- ✅ Работа в виртуальном окружении .venv

---

**Дата выполнения:** 14 Января 2026  
**Технологии:** Python, FastAPI, SQLAlchemy, Alembic, SQLite, HTML, CSS, JavaScript
