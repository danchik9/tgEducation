"""
Демонстрационный скрипт для показа работы агента деплоя
"""

import os
import sys
import time
import shutil
from deploy_agent import TelegramBotDeployAgent

def create_demo_token():
    """Создает временный .env файл с демо токеном для тестирования"""
    print("📝 Создание демо конфигурации...")
    
    # Сохраняем оригинальный .env
    if os.path.exists('.env'):
        shutil.copy('.env', '.env.backup')
    
    # Создаем демо .env с невалидным токеном для демонстрации
    demo_env = """# Demo configuration для тестирования
BOT_TOKEN=123456789:ABC-DEF1234ghIkl-zyx57W2v1u123ew11-DEMO

# Другие настройки (при необходимости)
# ADMIN_IDS=123456789,987654321
# WEBHOOK_URL=https://your-domain.com/webhook"""
    
    with open('.env.demo', 'w') as f:
        f.write(demo_env)
    
    print("✅ Демо конфигурация создана в .env.demo")

def restore_original_env():
    """Восстанавливает оригинальный .env файл"""
    if os.path.exists('.env.backup'):
        shutil.move('.env.backup', '.env')
        print("✅ Оригинальная конфигурация восстановлена")

def demo_agent_functionality():
    """Демонстрирует функциональность агента"""
    print("🎭 Демонстрация функциональности агента деплоя")
    print("=" * 50)
    
    agent = TelegramBotDeployAgent()
    
    print("\n1️⃣ Проверка окружения:")
    result = agent.check_environment()
    print(f"   Результат: {'✅ Успешно' if result else '❌ Ошибка'}")
    
    print("\n2️⃣ Установка зависимостей:")
    result = agent.install_dependencies()
    print(f"   Результат: {'✅ Успешно' if result else '❌ Ошибка'}")
    
    print("\n3️⃣ Информация о проекте:")
    print(f"   📁 Директория проекта: {agent.project_dir}")
    print(f"   🔧 Статус: {'Запущен' if agent.is_running else 'Остановлен'}")
    
    print("\n4️⃣ Структура проекта:")
    for root, dirs, files in os.walk('.'):
        # Пропускаем скрытые папки и __pycache__
        dirs[:] = [d for d in dirs if not d.startswith('.') and d != '__pycache__']
        
        level = root.replace('.', '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"   {indent}📁 {os.path.basename(root)}/")
        
        subindent = ' ' * 2 * (level + 1)
        for file in files:
            if not file.startswith('.') and not file.endswith('.pyc'):
                icon = "🐍" if file.endswith('.py') else "📄"
                print(f"   {subindent}{icon} {file}")
        
        # Ограничиваем глубину для читаемости
        if level > 2:
            break
    
    print("\n5️⃣ Доступные команды агента:")
    commands = [
        ("deploy", "Полный деплой (проверка + установка + запуск)"),
        ("start", "Только запуск бота"),
        ("stop", "Остановка бота"),
        ("restart", "Перезапуск бота"),
        ("daemon", "Режим демона с автоперезапуском")
    ]
    
    for cmd, desc in commands:
        print(f"   🚀 python3 deploy_agent.py --mode {cmd}")
        print(f"      {desc}")
    
    print("\n6️⃣ Быстрый запуск:")
    print("   🎯 ./start_server.sh")
    print("      Интерактивный скрипт для быстрого запуска")

def show_help():
    """Показывает справку по использованию"""
    print("\n📚 Справка по использованию:")
    print("=" * 30)
    
    help_text = """
🔧 Настройка:
   1. Отредактируйте .env файл
   2. Замените YOUR_BOT_TOKEN_HERE на реальный токен
   3. Получите токен у @BotFather в Telegram

🚀 Запуск:
   Простой:     ./start_server.sh
   Полный:      python3 deploy_agent.py --mode deploy
   Демон:       python3 deploy_agent.py --mode daemon

📊 Мониторинг:
   Логи:        tail -f deploy_agent.log
   Процессы:    ps aux | grep run.py
   Статус:      python3 deploy_agent.py --mode start

🛠️ Управление:
   Остановка:   python3 deploy_agent.py --mode stop
   Перезапуск:  python3 deploy_agent.py --mode restart

🔒 Безопасность:
   - Никогда не публикуйте BOT_TOKEN
   - Используйте HTTPS для webhook
   - Регулярно обновляйте зависимости
"""
    print(help_text)

def main():
    """Главная функция демонстрации"""
    print("🤖 Демонстрация агента деплоя для Telegram бота")
    print("=" * 55)
    
    try:
        # Демонстрация функциональности
        demo_agent_functionality()
        
        # Создание демо конфигурации
        create_demo_token()
        
        # Показ справки
        show_help()
        
        print("\n✨ Демонстрация завершена!")
        print("\n🎯 Следующие шаги:")
        print("   1. Настройте реальный BOT_TOKEN в .env")
        print("   2. Запустите: ./start_server.sh")
        print("   3. Мониторьте логи: tail -f deploy_agent.log")
        
    except KeyboardInterrupt:
        print("\n\n🛑 Демонстрация прервана пользователем")
    except Exception as e:
        print(f"\n❌ Ошибка в демонстрации: {e}")
    finally:
        # Восстанавливаем оригинальную конфигурацию (если была)
        pass  # Оставляем .env.demo как пример

if __name__ == '__main__':
    main()