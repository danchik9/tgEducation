from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def get_start_keyboard():
    """Получить клавиатуру первой главы"""
    return [
        [InlineKeyboardButton("📚 Начать курс", callback_data='course_menu')],
        [InlineKeyboardButton("❓ Справка", callback_data='help'), InlineKeyboardButton("ℹ️ О боте", callback_data='about')]
    ]


def get_course_parts_keyboard():
    return [
        [InlineKeyboardButton("🧱 Глава 1: Первые шаги", callback_data='course_1_1')],
        [InlineKeyboardButton("🔥 Глава 2: Выживание", callback_data='course_1_2')],
        [InlineKeyboardButton("🍖 Глава 3: Питание", callback_data='course_1_3')],
        [InlineKeyboardButton("🏠 Главное меню", callback_data='back')],
    ]


def get_chapter_1_1_keyboard():
    """Получить клавиатуру первой главы"""
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("➡️ Следующая глава", callback_data='course_1_2')],
            [InlineKeyboardButton("📚 Меню курса", callback_data='course_menu')]
        ]
    )


def get_chapter_1_2_keyboard():
    """Получить клавиатуру второй главы"""
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("⬅️ Предыдущая", callback_data='course_1_1'),
             InlineKeyboardButton("➡️ Следующая", callback_data='course_1_3')],
            [InlineKeyboardButton("📚 Меню курса", callback_data='course_menu')]
        ]
    )


def get_chapter_1_3_keyboard():
    """Получить клавиатуру третьей главы"""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Предыдущая глава", callback_data='course_1_2')],
        [InlineKeyboardButton("🎉 Курс завершен!", callback_data='course_completed')],
        [InlineKeyboardButton("📚 Меню курса", callback_data='course_menu')]
    ])


def get_completion_keyboard():
    """Получить клавиатуру завершения курса"""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🏠 Главное меню", callback_data='main_menu')]
    ])


def get_help_keyboard():
    """Получить клавиатуру справки"""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📚 К курсу", callback_data='course_menu')],
        [InlineKeyboardButton("🏠 Главное меню", callback_data='main_menu')]
    ])


def get_about_keyboard():
    """Получить клавиатуру информации о боте"""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📚 Начать обучение", callback_data='course_menu')],
        [InlineKeyboardButton("🏠 Главное меню", callback_data='main_menu')]
    ])
