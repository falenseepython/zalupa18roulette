# 🎰 Telegram Bot с Рулеткой

Telegram бот с интерактивной веб-панелью рулетки и системой уведомлений.

## ✨ Функции

- 🎰 Интерактивная рулетка с 6 призами
- 🌐 Telegram Web App интеграция
- 🔔 Система уведомлений о действиях пользователей
- 📊 Статистика по пользователям
- 🎨 Адаптивный дизайн под тему Telegram

## 🚀 Быстрый старт

### 1. Развертывание на Railway

#### Основной бот:
1. Загрузите файлы на GitHub
2. Создайте проект на Railway
3. Добавьте переменные:
   ```
   BOT_TOKEN=8698162019:AAELC80MxKfXeFDUO02pN_ryXGXTBdGYxhY
   WEB_APP_URL=https://podpiskach.live/zcdjtggu
   NOTIFICATION_BOT_URL=https://ваш-бот-уведомлений.railway.app
   PORT=5000
   ```

#### Бот уведомлений:
1. Загрузите папку `notification-bot/` на GitHub
2. Создайте проект на Railway
3. Добавьте переменные:
   ```
   NOTIFICATION_BOT_TOKEN=8623082452:AAGLAXZor-DXH9s4zdGxAWJJG9ZJb4Qrq4c
   ADMIN_CHAT_ID=8868297624
   PORT=5001
   ```

### 2. Настройка Web App

@BotFather → /mybots → ваш бот → Menu Button → URL: `https://podpiskach.live/zcdjtggu`

## 📁 Структура проекта

```
roulette-bot-final/
├── bot.py                    # Основной бот
├── index.html                # Веб-панель рулетки
├── requirements.txt          # Зависимости
├── Dockerfile               # Конфигурация Docker
├── railway.json             # Настройки Railway
├── .gitignore              # Исключения git
├── .env.example            # Пример конфигурации
└── notification-bot/       # Бот уведомлений
    ├── notification_bot.py
    ├── requirements.txt
    ├── railway.json
    ├── nixpacks.toml
    ├── .gitignore
    └── .env.example
```

## 🎯 Призы рулетки

- 🎁 Бонус 100 монет
- 💎 Бонус 200 монет
- 🌟 Бонус 300 монет
- 🎉 Джекпот 500 монет
- ⭐ Бонус 150 монет
- 🍀 Попробуй снова

## 🔔 Уведомления

Бот уведомлений отправляет сообщения о:
- 🚀 Запусках бота (/start)
- 🌐 Открытиях веб-панели
- 📊 Статистике пользователей

## 🛠️ Технологии

- Python 3.11
- Flask (веб-сервер)
- python-telegram-bot (Telegram API)
- Railway (хостинг)
- Telegram Web App API