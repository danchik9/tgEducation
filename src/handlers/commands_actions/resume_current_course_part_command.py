from telegram import Update
from telegram.ext import ContextTypes
from .todo_command import todo_command

async def resume_current_course_part_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /resume_current_course_part"""
    await todo_command(update, context) 