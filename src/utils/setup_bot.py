"""
Скрипт для настройки телеграм бота
"""

import os
import sys

def create_env_file():
    """Создает .env файл если его нет"""
    if not os.path.exists('.env'):
        token = input("Введите токен вашего бота (получить можно у @BotFather): ")
        
        with open('.env', 'w') as f:
            f.write(f"BOT_TOKEN={token}\n")
        
        print("✅ Файл .env создан успешно!")
        return True
    else:
        print("📁 Файл .env уже существует")
        return False

def check_requirements():
    """Проверяет установлены ли зависимости"""
    try:
        import telegram
        import dotenv
        print("✅ Все зависимости установлены")
        return True
    except ImportError as e:
        print(f"❌ Не установлены зависимости: {e}")
        print("Установите их командой: pip install -r requirements.txt")
        return False

def main():
    print("🤖 Настройка Telegram бота")
    print("=" * 40)
    
    # Проверяем зависимости
    if not check_requirements():
        sys.exit(1)
    
    # Создаем .env файл
    env_created = create_env_file()
    
    print("\n📋 Инструкции:")
    print("1. Получите токен бота у @BotFather в Telegram")
    if env_created:
        print("2. Токен уже добавлен в .env файл")
    else:
        print("2. Проверьте правильность токена в .env файле")
    print("3. Запустите бота командой: python bot.py")
    print("4. Найдите вашего бота в Telegram и отправьте /start")
    
    print("\n🚀 Готово к запуску!")

if __name__ == '__main__':
    main()