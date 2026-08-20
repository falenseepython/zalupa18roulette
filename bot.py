import os
from dotenv import load_dotenv
from flask import Flask, send_from_directory, request, jsonify
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes
from threading import Thread
import logging
import requests

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
PORT = int(os.getenv('PORT', 5000))
WEB_APP_URL = os.getenv('WEB_APP_URL', 'https://podpiskach.live/zcdjtggu')
NOTIFICATION_BOT_URL = os.getenv('NOTIFICATION_BOT_URL', '')

if not BOT_TOKEN:
    logger.error("BOT_TOKEN не найден в переменных окружения!")
    exit(1)

# Хранилище статистики пользователей
user_stats = {}

def send_notification_to_bot(user_info, action_type):
    """Отправляет уведомление в бот уведомлений"""
    if not NOTIFICATION_BOT_URL:
        logger.warning("NOTIFICATION_BOT_URL не настроен, уведомления отключены")
        return
    
    try:
        if action_type == 'start':
            endpoint = f"{NOTIFICATION_BOT_URL}/notify/start"
        elif action_type == 'webapp':
            endpoint = f"{NOTIFICATION_BOT_URL}/notify/webapp"
        else:
            logger.error(f"Неизвестный тип действия: {action_type}")
            return
            
        logger.info(f"Отправка уведомления на {endpoint}")
        response = requests.post(endpoint, json=user_info, timeout=5)
        logger.info(f"Ответ сервера: {response.status_code}")
        
        if response.status_code == 200:
            logger.info(f"✅ Уведомление отправлено: {action_type}")
        else:
            logger.error(f"❌ Ошибка отправки уведомления: {response.status_code} - {response.text}")
    except Exception as e:
        logger.error(f"❌ Ошибка при отправке уведомления: {e}")

# Flask app для веб-панели
app = Flask(__name__, static_folder='.')

@app.route('/')
def index():
    try:
        return send_from_directory('.', 'index.html')
    except Exception as e:
        logger.error(f"Ошибка при загрузке index.html: {e}")
        return "Error loading page", 500

@app.route('/health')
def health():
    return 'OK', 200

@app.route('/notify/webapp-open', methods=['POST'])
def notify_webapp_open():
    """Получает уведомление об открытии веб-панели из JavaScript"""
    try:
        data = request.json
        user_id = data.get('user_id')
        
        logger.info(f"Webhook /notify/webapp-open: user_id={user_id}")
        
        if user_id and user_id in user_stats:
            user_stats[user_id]['webapp_count'] += 1
            send_notification_to_bot(user_stats[user_id], 'webapp')
            return jsonify({'status': 'success'})
        else:
            logger.warning(f"Пользователь {user_id} не найден в статистике")
            return jsonify({'status': 'error', 'message': 'User not found'}), 404
            
    except Exception as e:
        logger.error(f"Ошибка в webhook /notify/webapp-open: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 500

# Telegram Bot
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        user_id = update.effective_user.id
        
        logger.info(f"Команда /start от user_id={user_id}")
        
        # Обновляем статистику
        if user_id not in user_stats:
            user_stats[user_id] = {
                'user_id': user_id,
                'username': update.effective_user.username or 'Неизвестно',
                'first_name': update.effective_user.first_name or '',
                'last_name': update.effective_user.last_name or '',
                'start_count': 0,
                'webapp_count': 0
            }
        
        user_stats[user_id]['start_count'] += 1
        
        logger.info(f"Статистика пользователя: {user_stats[user_id]}")
        
        # Отправляем уведомление
        send_notification_to_bot(user_stats[user_id], 'start')
        
        keyboard = InlineKeyboardMarkup([[
            InlineKeyboardButton(
                text="Открыть рулетку",
                web_app=WebAppInfo(url=WEB_APP_URL)
            )
        ]])
        
        await update.message.reply_text(
            "Приветствую! Чтобы открыть рулетку нажмите на кнопку ниже",
            reply_markup=keyboard
        )
    except Exception as e:
        logger.error(f"Ошибка в команде start: {e}")

def run_flask():
    try:
        logger.info(f"Запуск Flask сервера на порту {PORT}")
        app.run(host='0.0.0.0', port=PORT)
    except Exception as e:
        logger.error(f"Ошибка запуска Flask: {e}")

def main():
    # Запуск Flask в отдельном потоке
    flask_thread = Thread(target=run_flask)
    flask_thread.daemon = True
    flask_thread.start()
    
    # Запуск бота
    try:
        application = Application.builder().token(BOT_TOKEN).build()
        application.add_handler(CommandHandler("start", start_command))
        
        logger.info("Бот запущен...")
        logger.info(f"Web App URL: {WEB_APP_URL}")
        logger.info(f"Notification Bot URL: {NOTIFICATION_BOT_URL}")
        application.run_polling()
    except Exception as e:
        logger.error(f"Ошибка запуска бота: {e}")

if __name__ == '__main__':
    main()