import os
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

# Получаем токен бота из переменных окружения
# Приоритет: DEBUG_BOT_TOKEN -> BOT_TOKEN -> ошибка
BOT_TOKEN = os.getenv('DEBUG_BOT_TOKEN') or os.getenv('BOT_TOKEN')

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден в переменных окружения. Проверьте DEBUG_BOT_TOKEN или BOT_TOKEN")

# Другие настройки
ADMIN_IDS = []  # Список ID администраторов
WEBHOOK_URL = os.getenv('DEBUG_BOT_URL') or os.getenv('WEBHOOK_URL')  # URL для webhook (если используется)