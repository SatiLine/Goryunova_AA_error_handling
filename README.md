# Лабораторная работа: Обработка ошибок, валидация и логирование в FastAPI

## Задание 0. Подготовительный этап: создание проекта и первого коммита

6. Создайте структуру директорий:
![alt text](images/image.png)

7. В app/config.py создайте минимальный класс настроек:
![alt text](images/image-1.png)

8. В app/main.py создайте минимальное приложение FastAPI:
![alt text](images/image-2.png)

9. Запустите приложение и проверьте, что оно работает:
![alt text](images/image-3.png)

## Задание 1. Пользовательские исключения и их обработчики

1. В файле app/exceptions.py определите два пользовательских исключения:
![alt text](images/image-4.png)

2. В файле app/schemas.py создайте единую модель ответа об ошибке (согласованный формат):
![alt text](images/image-5.png)

3. В файле app/handlers.py зарегистрируйте обработчики для ваших исключений:
![alt text](images/image-6.png)

4. Подключите обработчики в app/main.py:
![alt text](images/image-7.png)

5. Создайте тестовые эндпоинты в app/routers/test_routes.py:
![alt text](images/image-8.png)

6. В app/routers/\_\_init__.py экспортируйте роутеры:
![alt text](images/image-9.png)

7. Проверьте работу:
![alt text](images/image-10.png)
![alt text](images/image-11.png)
![alt text](images/image-12.png)
![alt text](images/image-13.png)

## Задание 2. Логирование ошибок с Loguru

1. Создайте файл app/logging_config.py:
![alt text](images/image-14.png)

2. Создайте функцию для безопасного извлечения тела запроса (с ограничением размера) в app/logging_config.py:
![alt text](images/image-15.png)

3. Создайте вспомогательную функцию для логирования ошибок в app/logging_config.py:
![alt text](images/image-16.png)

4. Интегрируйте логгер в обработчики ошибок в app/handlers.py:
![alt text](images/image-17.png)

5. Добавьте обработчик глобальных исключений в app/main.py:
![alt text](images/image-18.png)

6. Создайте тестовые маршруты для проверки логирования:
![alt text](images/image-19.png)

7. Проверьте:
![alt text](images/image-20.png)
![alt text](images/image-21.png)
![alt text](images/image-22.png)
![alt text](images/image-23.png)
![alt text](images/image-24.png)
![alt text](images/image-25.png)

## Задание 3. Валидация данных и кастомная обработка ошибок валидации

1. В app/schemas.py добавьте модель пользователя:
![alt text](images/image-26.png)

2. В app/handlers.py создайте обработчик для RequestValidationError:
![alt text](images/image-27.png)

3. Подключите обработчик в app/main.py:
![alt text](images/image-30.png)

4. Создайте эндпоинт для регистрации пользователя в app/routers/users.py:
![alt text](images/image-29.png)

5. Проверьте:
![alt text](images/image-31.png)
![alt text](images/image-32.png)
![alt text](images/image-33.png)
![alt text](images/image-34.png)

## Задание 4. Problem Details для ошибок валидации (422)

1. В app/schemas.py добавьте модель ProblemDetails:
![alt text](images/image-35.png)

2. Модифицируйте обработчик validation_exception_handler в app/handlers.py, чтобы возвращать ProblemDetails:
![alt text](images/image-36.png)

3. Добавьте документацию для эндпоинта POST /users/register с указанием возможного ответа 422. В app/routers/users.py:
![alt text](images/image-37.png)

4. Проверьте в Swagger UI: у эндпоинта POST /users/register должен быть описан ответ 422 с примером.
![alt text](images/image-38.png)

## Задание 5. Самостоятельная работа

1. Добавьте middleware для генерации и прокидывания X-Request-ID
![alt text](images/image-39.png)

2. Добавьте обработчик HTTPException
![alt text](images/image-40.png)

3. Добавьте валидацию сложных паролей
![alt text](images/image-41.png)

4. Напишите тесты для проверки обработки ошибок
![alt text](images/image-42.png)
![alt text](images/image-43.png)
![alt text](images/image-44.png)
![alt text](images/image-45.png)

5. Добавьте ротацию логов по размеру файла
![alt text](images/image-46.png)

