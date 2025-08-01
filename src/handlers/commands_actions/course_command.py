from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes

from src.keyboards.KeyboardItems import get_course_parts_keyboard, get_start_keyboard
from src.models.userData.user_data import UserData
from src.texts.app_texts_controller import get_course_menu_text, get_start_text

"""Обработчик команды /course - Главное меню курса"""
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    appUserData = UserData(
        name = user.first_name,
    )
    welcome_message = get_start_text(appUserData)
    reply_markup = ReplyKeyboardMarkup(
        keyboard= get_start_keyboard() ,
        resize_keyboard=True,
        one_time_keyboard=True,
    )

    await update.message.reply_text(welcome_message, reply_markup=reply_markup, parse_mode='Markdown')

"""Обработчик команды /course - Главное меню курса"""
async def course_command_show_course_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    appUserData = UserData(
        name = user.first_name,
    )
    welcome_message = get_course_menu_text(appUserData)
    reply_markup = ReplyKeyboardMarkup(
        keyboard=get_course_parts_keyboard(),
        resize_keyboard=True,
        one_time_keyboard=True,
    )

    await update.message.reply_text(welcome_message, reply_markup=reply_markup, parse_mode='Markdown')


async def course_show_1_1_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /course_1_1"""
    welcome_message = await get_chapter_1_1_text()
    reply_markup = get_chapter_1_1_keyboard()

    await update.message.reply_text(welcome_message, reply_markup=reply_markup, parse_mode='HTML')

async def course_show_1_2_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /course_1_2"""
    welcome_message = await get_chapter_1_2_text()
    reply_markup = get_chapter_1_2_keyboard()
    
    await update.message.reply_text(welcome_message, reply_markup=reply_markup, parse_mode='HTML')

async def course_show_1_3_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /course_1_3"""
    welcome_message = await get_chapter_1_3_text()
    reply_markup = get_chapter_1_3_keyboard()
    
    await update.message.reply_text(welcome_message, reply_markup=reply_markup, parse_mode='HTML')