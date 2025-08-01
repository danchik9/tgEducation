from telegram import InlineKeyboardButton


class KeyboardButton:
    inlineKeyboardButton:InlineKeyboardButton
    text: str
    callback_data: str

    def __init__(self, button: InlineKeyboardButton):
        self.text = button.text
        self.callback_data = button.callback_data
        self.inlineKeyboardButton = button