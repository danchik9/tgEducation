#!/bin/bash

# Скрипт для запуска телеграм бота
echo "🚀 Запуск телеграм бота..."

# Проверка наличия Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 не найден. Установите Python 3.8 или выше"
    exit 1
fi

# Проверка наличия файлов
if [ ! -f "run.py" ]; then
    echo "❌ Файл run.py не найден в текущей директории"
    exit 1
fi

if [ ! -f ".env" ]; then
    echo "❌ Файл .env не найден. Создайте его с BOT_TOKEN"
    exit 1
fi

# Проверка токена в .env
if grep -q "YOUR_BOT_TOKEN_HERE" .env; then
    echo "⚠️  ВНИМАНИЕ: Замените YOUR_BOT_TOKEN_HERE на реальный токен бота в файле .env"
    echo "Продолжить? (y/N)"
    read -r response
    if [[ ! "$response" =~ ^[Yy]$ ]]; then
        echo "Отменено пользователем"
        exit 1
    fi
fi

# Запуск агента деплоя
python3 deploy_agent.py --mode deploy

echo "✅ Бот запущен! Логи сохраняются в deploy_agent.log"
echo "Для остановки используйте: python3 deploy_agent.py --mode stop"