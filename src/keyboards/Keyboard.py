from _ast import List

from src.keyboards.KeyboardItems import KeyboardButton


#клавиатура, которая может быть снизу экрана
class Keyboard:
    buttons: List[KeyboardButton]

    def __init__(self, buttons: List[KeyboardButton]):
        self.buttons = buttons