from telegram.ext import Application

from src.handlers.app_handlers_controller import AppHandlersController
from src.handlers.commands_actions import error_handler

class AppController:
    application:Application

    def __init__(self, application:Application):
        self.application = application

        handlersController: AppHandlersController = AppHandlersController()

        # Добавляем обработчики всех событий
        for handler in handlersController.allHandlers:
            self.application.add_handler(handler)

        # Добавляем обработчик текстовых сообщений
        self.application.add_handler(handlersController.messageHandler)

        # Добавляем обработчик ошибок
        self.application.add_error_handler(error_handler)