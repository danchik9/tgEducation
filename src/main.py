"""
Главный файл Telegram бота для обучения
"""
import logging

from telegram import Update
from telegram.ext import Application

from src.app_controller import AppController

from src.config import BOT_TOKEN

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def main() -> None:
    """Главная функция для запуска бота"""
    
    # Создаем приложение
    application = Application.builder().token(BOT_TOKEN).build()

    # Добавляем обработчики команд
    AppController(application)
    
    logger.info("Бот запускается...")
    
    # Запускаем бота
    application.run_polling(allowed_updates=Update.ALL_TYPES)
    
    logger.info("Бот остановлен.")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        logger.info("Получен сигнал остановки. Завершение работы...")
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}")