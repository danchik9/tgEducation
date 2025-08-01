from typing import List

from telegram import Update
from telegram.ext import CallbackQueryHandler, ContextTypes
from telegram.ext import CommandHandler, MessageHandler, filters

from .commands_actions import course_command_show_course_menu, resume_current_course_part_command
from .commands_actions.course_command import course_show_1_1_command, course_show_1_2_command, course_show_1_3_command, \
    start_command

"""Обработчик callback-запросов от inline-кнопок"""
async def course_callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:

    callback_data = update.message.text

    if callback_data == "📚 Начать курс":
        await course_command_show_course_menu(update, context)
        return

    await update.message.reply_text(f"TODO Command:'{callback_data}'")



class AppCommandHandler:
    def __init__(self, commandHandler: CommandHandler, textCommandHandler: CommandHandler):
        self.commandHandler = commandHandler
        self.textCommandHandler = textCommandHandler

class AppHandlersController:
    commandsToDO = [
        CommandHandler("resume_current_course_part", resume_current_course_part_command),
    ]

    allHandlers: List[CommandHandler] = [
        CommandHandler("start", start_command),

        CommandHandler("course", course_command_show_course_menu),
        CommandHandler("course_1_1", course_show_1_1_command),
        CommandHandler("course_1_2", course_show_1_2_command),
        CommandHandler("course_1_3", course_show_1_3_command),

        #TODO пока back == start команде, надо поменять
        CommandHandler("back", start_command),

        #забыл зачем это, не трогать
        CallbackQueryHandler(course_callback_handler)
    ]

    # перехватчик всех сообщений из ввода
    messageHandler: MessageHandler = MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        course_callback_handler
    )
