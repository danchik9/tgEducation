from telegram import Update
from telegram.ext import ContextTypes

async def todo_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /todo"""
    user = update.effective_user
    welcome_message = f"""

TODO
!!!
Этот экран еще не сделан
!!!

Доступные команды:
/back - Назад
    """
    await update.message.reply_text(welcome_message) 