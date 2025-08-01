# 🔧 Настройка переменных окружения

## Environment Secrets (Рекомендуется)

Если вы используете платформу с поддержкой Environment Secrets (GitHub Codespaces, Railway, Heroku и т.д.), создайте следующие переменные:

### DEBUG_BOT_TOKEN
```
Имя: DEBUG_BOT_TOKEN
Значение: ваш_токен_бота_из_@BotFather
```

### DEBUG_BOT_URL (опционально)
```
Имя: DEBUG_BOT_URL  
Значение: https://your-domain.com/webhook
```

## Локальная настройка через .env

Если переменные окружения недоступны, используйте файл `.env`:

```bash
# Откройте файл .env
nano .env

# Замените содержимое на:
BOT_TOKEN=ваш_токен_бота_из_@BotFather
WEBHOOK_URL=https://your-domain.com/webhook
```

## Приоритет загрузки

Система проверяет токены в следующем порядке:
1. `DEBUG_BOT_TOKEN` (переменная окружения)
2. `BOT_TOKEN` (из .env файла)
3. Ошибка, если ничего не найдено

## Получение токена

1. Откройте Telegram
2. Найдите [@BotFather](https://t.me/botfather)
3. Отправьте команду `/newbot`
4. Следуйте инструкциям
5. Скопируйте полученный токен

Пример токена: `123456789:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`

## Проверка настройки

```bash
# Проверить переменные окружения
python3 -c "import os; print('DEBUG_BOT_TOKEN:', bool(os.getenv('DEBUG_BOT_TOKEN')))"

# Проверить .env файл
python3 -c "from dotenv import load_dotenv; import os; load_dotenv(); print('BOT_TOKEN:', bool(os.getenv('BOT_TOKEN')))"
```

## Запуск сервера

После настройки токена:

```bash
# Автоматический деплой
python3 deploy_agent.py --mode deploy

# Или быстрый запуск
./start_server.sh
```

## Безопасность

⚠️ **ВАЖНО**: Никогда не публикуйте токен бота в публичных репозиториях!

- Добавьте `.env` в `.gitignore`
- Используйте Environment Secrets для продакшена
- Регулярно меняйте токены при подозрении на компрометацию