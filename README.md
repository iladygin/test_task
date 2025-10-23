# Скрипт получения остатков с Wildberries API

### Описание файлов
- **models/stocks_report_model.py** - класс, в полях которого хранятся атрибуты таблицы. Удобный сериализатор данных в tuple для SQL запросов.
- **services/database.py** - работа с БД: создание таблицы, обновление записей.
- **services/wildberries_api.py** - генератор и обработчик запросов WB.
- **app.py** - главная логика программы.

### Замечания
1) Разработка и тестирвание проводилось на ОС Ubuntu, поэтому инструкция ниже приведена для нее. При необходимости могу дополнить запуском под Windows.
2) Скрипт выполняется как минимум около 1 минуты, почему так происходит описано в комментариях в файле wildberries_api.py. Можно ускорить, поставив sleep не на минуту, а на 1 секунду.

### Запуск
1) Устновливаем зависимости:
```
sudo apt install python3-pip
pip install python-dotenv --break-system-packages
pip install psycopg2-binary --break-system-packages

sudo apt install postgresql postgresql-contrib
```
2) Подключаемся к Postgres через терминал:
```
sudo -u postgres psql
```
3) Создаем БД и пользователя:
```
-- Создаем пользователя
CREATE USER wb_admin WITH PASSWORD 'wb_admin';

-- Создаем базу данных
CREATE DATABASE wb OWNER wb_admin;

-- Даем все права пользователю
GRANT ALL PRIVILEGES ON DATABASE wb TO wb_admin;

-- Выйти
\q
```
4) Положить .env файл в корень проекта.

5) Переходим в корневую папку репозитория и запускаем программу:
```
python3 app.py
```
В случае успешной работы должна вывестись строка с количеством обработанных запросов. 