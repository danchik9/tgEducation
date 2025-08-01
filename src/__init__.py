"""
Модуль Telegram бота
"""
from src.main import main
from src.config import BOT_TOKEN
from src.app_controller import AppController


__all__ = [
    'main',
    'BOT_TOKEN',
    'AppController'
]