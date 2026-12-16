# ==============================================================================
# НАСТРОЙКИ TELEGRAM-БОТА «СТОП, МОШЕННИК!» (РЕЗЕРВНЫЙ КОНФИГ)
# Приоритет загрузки настроек:
# 1. Панель управления BotHost (Переменные окружения / os.environ) — ВЫСШИЙ ПРИОРИТЕТ
# 2. Файл values.env или .env (если лежит рядом с bot.py)
# 3. Значения из этого файла config.py
# ==============================================================================

BOT_TOKEN = "вставьте_сюда_токен_от_BotFather"
API_KEY = "вставьте_сюда_api_ключ"

# Telegram ID администратора для получения файла stats.csv в чате по команде /stats
# Просто вставьте цифры после знака = (например: ADMIN_ID = 123456789)
ADMIN_ID = ""

BASE_URL = "https://api.aijuju.rest/v1"
MODEL_NAME = "deepseek-v4.1-flash-1017"
AI_TIMEOUT = 25.0

# Прокси для запросов к ИИ (например: http://user:pass@ip:port или socks5://user:pass@ip:port)
# Оставьте пустым (или задайте "off" в панели BotHost) для работы напрямую
AI_PROXY_URL = ""

# Прокси для Telegram Bot API (на BotHost в Нидерландах не требуется — оставьте пустым)
PROXY_URL = ""

# Дополнительные значения (можно добавлять любые свои пары "КЛЮЧ": "ЗНАЧЕНИЕ")
CUSTOM_VALUES = {
    "MAX_HISTORY": "6",
    "TEMPERATURE": "0.2",
    "MAX_TOKENS": "2000",
    "EXTRA_SYSTEM_NOTE": "",
    "MAX_INPUT_CHARS": "3500",
    "RATE_LIMIT_MAX": "8",
    "RATE_LIMIT_WINDOW": "60",
    "GLOBAL_RATE_LIMIT_MAX": "60",
    "GLOBAL_RATE_LIMIT_WINDOW": "60",
    "ALLOW_GROUPS": "false",
}
