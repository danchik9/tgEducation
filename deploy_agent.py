"""
Агент для деплоя и хостинга телеграм бота
Автоматизирует процесс запуска и управления сервером с ботом
"""

import os
import sys
import subprocess
import signal
import time
import logging
from pathlib import Path

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
    handlers=[
        logging.FileHandler('deploy_agent.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class TelegramBotDeployAgent:
    """Агент для управления деплоем телеграм бота"""
    
    def __init__(self, project_dir=None):
        self.project_dir = project_dir or os.getcwd()
        self.bot_process = None
        self.is_running = False
        
    def check_environment(self):
        """Проверка окружения и зависимостей"""
        logger.info("Проверка окружения...")
        
        # Проверка Python
        python_version = sys.version_info
        if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
            logger.error("Требуется Python 3.8 или выше")
            return False
            
        # Проверка файлов проекта
        required_files = ['run.py', 'requirements.txt', '.env']
        for file in required_files:
            if not os.path.exists(os.path.join(self.project_dir, file)):
                logger.error(f"Отсутствует файл: {file}")
                return False
                
        # Проверка BOT_TOKEN
        debug_token = os.getenv('DEBUG_BOT_TOKEN')
        env_token = os.getenv('BOT_TOKEN')
        
        if debug_token:
            logger.info("✅ Найден DEBUG_BOT_TOKEN в переменных окружения")
        elif env_token and env_token != 'YOUR_BOT_TOKEN_HERE':
            logger.info("✅ Найден BOT_TOKEN в переменных окружения")
        else:
            # Проверяем .env файл
            env_file = os.path.join(self.project_dir, '.env')
            if os.path.exists(env_file):
                with open(env_file, 'r') as f:
                    content = f.read()
                    if 'YOUR_BOT_TOKEN_HERE' in content:
                        logger.warning("ВНИМАНИЕ: Требуется настроить BOT_TOKEN")
                        logger.warning("Варианты:")
                        logger.warning("1. Установить DEBUG_BOT_TOKEN в Environment secrets")
                        logger.warning("2. Заменить YOUR_BOT_TOKEN_HERE в файле .env")
            else:
                logger.error("Не найден токен бота! Установите DEBUG_BOT_TOKEN или создайте .env")
                
        logger.info("✅ Проверка окружения завершена")
        return True
        
    def install_dependencies(self):
        """Установка зависимостей"""
        logger.info("Установка зависимостей...")
        
        try:
            # Попытка установки с pip
            result = subprocess.run([
                sys.executable, '-m', 'pip', 'install', '--break-system-packages', 
                '-r', 'requirements.txt'
            ], check=True, capture_output=True, text=True, cwd=self.project_dir)
            
            logger.info("✅ Зависимости установлены успешно")
            return True
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Ошибка установки зависимостей: {e}")
            logger.error(f"STDOUT: {e.stdout}")
            logger.error(f"STDERR: {e.stderr}")
            return False
            
    def start_bot(self):
        """Запуск телеграм бота"""
        if self.is_running:
            logger.warning("Бот уже запущен")
            return True
            
        logger.info("Запуск телеграм бота...")
        
        try:
            # Запуск бота через run.py
            self.bot_process = subprocess.Popen([
                sys.executable, 'run.py'
            ], cwd=self.project_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            
            # Даём время на запуск
            time.sleep(3)
            
            # Проверяем, что процесс запустился
            if self.bot_process.poll() is None:
                self.is_running = True
                logger.info(f"✅ Бот запущен с PID: {self.bot_process.pid}")
                return True
            else:
                stdout, stderr = self.bot_process.communicate()
                logger.error(f"Ошибка запуска бота:")
                logger.error(f"STDOUT: {stdout.decode()}")
                logger.error(f"STDERR: {stderr.decode()}")
                return False
                
        except Exception as e:
            logger.error(f"Исключение при запуске бота: {e}")
            return False
            
    def stop_bot(self):
        """Остановка телеграм бота"""
        if not self.is_running or not self.bot_process:
            logger.warning("Бот не запущен")
            return True
            
        logger.info("Остановка телеграм бота...")
        
        try:
            # Мягкая остановка
            self.bot_process.terminate()
            
            # Ждём завершения
            try:
                self.bot_process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                # Принудительная остановка
                logger.warning("Принудительная остановка процесса")
                self.bot_process.kill()
                self.bot_process.wait()
                
            self.is_running = False
            self.bot_process = None
            logger.info("✅ Бот остановлен")
            return True
            
        except Exception as e:
            logger.error(f"Ошибка при остановке бота: {e}")
            return False
            
    def restart_bot(self):
        """Перезапуск телеграм бота"""
        logger.info("Перезапуск телеграм бота...")
        
        if self.is_running:
            if not self.stop_bot():
                return False
                
        return self.start_bot()
        
    def monitor_bot(self):
        """Мониторинг состояния бота"""
        if not self.is_running or not self.bot_process:
            return False
            
        # Проверяем, что процесс ещё работает
        if self.bot_process.poll() is not None:
            logger.error("Процесс бота завершился неожиданно")
            self.is_running = False
            self.bot_process = None
            return False
            
        return True
        
    def deploy(self):
        """Полный цикл деплоя"""
        logger.info("🚀 Начинаем деплой телеграм бота...")
        
        # Проверка окружения
        if not self.check_environment():
            logger.error("❌ Деплой остановлен: проблемы с окружением")
            return False
            
        # Установка зависимостей
        if not self.install_dependencies():
            logger.error("❌ Деплой остановлен: ошибка установки зависимостей")
            return False
            
        # Запуск бота
        if not self.start_bot():
            logger.error("❌ Деплой остановлен: ошибка запуска бота")
            return False
            
        logger.info("✅ Деплой завершён успешно!")
        logger.info("Бот запущен и готов к работе")
        return True
        
    def run_daemon(self):
        """Запуск в режиме демона с автоперезапуском"""
        logger.info("Запуск в режиме демона...")
        
        # Обработчик сигналов для graceful shutdown
        def signal_handler(signum, frame):
            logger.info("Получен сигнал остановки")
            self.stop_bot()
            sys.exit(0)
            
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
        
        restart_attempts = 0
        max_restart_attempts = 5
        
        while True:
            try:
                if not self.monitor_bot():
                    logger.warning("Бот не работает, попытка перезапуска...")
                    
                    if restart_attempts >= max_restart_attempts:
                        logger.error(f"Достигнуто максимальное количество попыток перезапуска ({max_restart_attempts})")
                        break
                        
                    if self.restart_bot():
                        restart_attempts = 0  # Сброс счётчика при успешном запуске
                        logger.info("Бот успешно перезапущен")
                    else:
                        restart_attempts += 1
                        logger.error(f"Попытка перезапуска {restart_attempts}/{max_restart_attempts} неудачна")
                        time.sleep(30)  # Ждём перед следующей попыткой
                        
                time.sleep(60)  # Проверяем каждую минуту
                
            except KeyboardInterrupt:
                logger.info("Остановка демона по запросу пользователя")
                break
            except Exception as e:
                logger.error(f"Ошибка в режиме демона: {e}")
                time.sleep(60)
                
        self.stop_bot()


def main():
    """Главная функция"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Агент для деплоя телеграм бота")
    parser.add_argument('--mode', choices=['deploy', 'start', 'stop', 'restart', 'daemon'], 
                       default='deploy', help='Режим работы')
    parser.add_argument('--project-dir', help='Путь к директории проекта')
    
    args = parser.parse_args()
    
    agent = TelegramBotDeployAgent(args.project_dir)
    
    if args.mode == 'deploy':
        success = agent.deploy()
        sys.exit(0 if success else 1)
        
    elif args.mode == 'start':
        success = agent.start_bot()
        if success:
            logger.info("Для остановки используйте: python deploy_agent.py --mode stop")
        sys.exit(0 if success else 1)
        
    elif args.mode == 'stop':
        success = agent.stop_bot()
        sys.exit(0 if success else 1)
        
    elif args.mode == 'restart':
        success = agent.restart_bot()
        sys.exit(0 if success else 1)
        
    elif args.mode == 'daemon':
        if not agent.deploy():
            logger.error("Не удалось выполнить первоначальный деплой")
            sys.exit(1)
        agent.run_daemon()


if __name__ == '__main__':
    main()