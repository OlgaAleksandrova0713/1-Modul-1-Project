_**Telegram Niko Bot**_
Телеграм-бот на Python, разработанный для обработки пользовательских 
команд и предоставления информации о щенках.


** Структура проекта **

PythonProject3/
│
├── handlers/
│   ├── __init__.py
│   ├── common.py
│   ├── echo.py
│   ├── inline_handlers.py
│   └── puppies_choice.py
│
├── keyboards/
│   ├── __init__.py
│   ├── inline_keyboard.py
│   ├── keyboards.py
│   └── puppy_keyboards.py
│
├── services/
│   ├── __init__.py
│   └── chat_gpt.py
│
├── utils/
│   ├── __init__.py
│   └── random_french_bulldog_puppies.py
│
├── .env
├── .env.example
├── .gitignore
├── config.py
├── main.py
├── README.md
├── requirements.txt
└── tasks.md


** handlers **
Обработчики команд и событий Telegram-бота

* `common.py` — обработчики команд:
  * `/start` — приветствие пользователя;
  * `/info` — информация о боте;
  * `/puppies` — просмотр щенков французского бульдога
* `echo.py` — обработчик команды `/echo`
* `inline_handlers.py` — обработка inline-кнопок и callback-запросов
* `puppies_choice.py` — логика выбора щенка пользователем

** keyboards **
Клавиатуры Telegram-бота

* `inline_keyboard.py` — inline-кнопки
* `keyboards.py` — основные клавиатуры бота
* `puppy_keyboards.py` — клавиатуры для выбора и просмотра щенков

** services **
Сервисный слой и бизнес-логика

* `chat_gpt.py` — взаимодействие с API ChatGPT

** utils **
Вспомогательные функции

* `random_french_bulldog_puppies.py` — получение случайной информации или изображений щенков французского бульдога

** config.py **

Загрузка и хранение настроек приложения из переменных окружения

** main.py

Точка входа в приложение. Запускает Telegram-бота и регистрирует обработчики

** .env

Секретные данные проекта (токены, ключи API и другие настройки)

** .env.example

Пример файла `.env` для настройки проекта

** requirements.txt

Список зависимостей Python-проекта

** tasks.md

Список задач, идей и планов по развитию проекта


 
Установка зависимостей
pip install python-dotenv
pip install aiogram

Фиксирование зависимостей
pip freeze > requirements.txt
pip install -r requirements.txt

