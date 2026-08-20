# 🚀 Полная инструкция по развертыванию

## 📁 Структура создана:

```
roulette-bot-final/
├── bot.py                    ✅ Основной бот с URL podpiskach.live/zcdjtggu
├── index.html                ✅ Веб-панель рулетки
├── requirements.txt          ✅ Зависимости
├── Dockerfile               ✅ Конфигурация Docker
├── railway.json             ✅ Настройки Railway
├── .gitignore              ✅ Исключения git
├── .env.example            ✅ Пример конфигурации
├── README.md               ✅ Документация
└── notification-bot/       ✅ Бот уведомлений
    ├── notification_bot.py
    ├── requirements.txt
    ├── railway.json
    ├── nixpacks.toml
    ├── .gitignore
    ├── .env.example
    └── README.md
```

## 🎯 Пошаговое развертывание:

### ШАГ 1: Основной бот на Railway

1. **Создайте репозиторий на GitHub** с названием `roulette-bot-final`
2. **Загрузите все файлы** из папки `roulette-bot-final/` (кроме `.env`)
3. **Создайте проект на Railway:**
   - New Project → Deploy from GitHub
   - Выберите `roulette-bot-final`
4. **Добавьте переменные:**
   ```
   BOT_TOKEN=8698162019:AAELC80MxKfXeFDUO02pN_ryXGXTBdGYxhY
   WEB_APP_URL=https://podpiskach.live/zcdjtggu
   NOTIFICATION_BOT_URL=https://ваш-бот-уведомлений.railway.app
   PORT=5000
   ```
5. **Разверните**

### ШАГ 2: Бот уведомлений на Railway

1. **Создайте репозиторий на GitHub** с названием `notification-bot`
2. **Загрузите файлы** из папки `roulette-bot-final/notification-bot/`
3. **Создайте проект на Railway:**
   - New Project → Deploy from GitHub
   - Выберите `notification-bot`
4. **Добавьте переменные:**
   ```
   NOTIFICATION_BOT_TOKEN=8623082452:AAGLAXZor-DXH9s4zdGxAWJJG9ZJb4Qrq4c
   ADMIN_CHAT_ID=8868297624
   PORT=5001
   ```
5. **Разверните**
6. **Скопируйте URL** (например: `https://notification-bot.up.railway.app`)

### ШАГ 3: Обновите основной бот

1. **В Railway для основного бота** обновите переменную:
   ```
   NOTIFICATION_BOT_URL=https://notification-bot.up.railway.app
   ```
2. **Redeploy**

### ШАГ 4: Настройка Web App

1. @BotFather → /mybots → ваш бот → Menu Button
2. **URL:** `https://podpiskach.live/zcdjtggu`

## ✅ Готово!

### Что работает:
- 🎰 Основной бот с рулеткой
- 🌐 Web App по URL `https://podpiskach.live/zcdjtggu`
- 🔔 Уведомления о запусках
- 🔔 Уведомления об открытиях веб-панели
- 📊 Статистика пользователей
- 🎨 Адаптивный дизайн Telegram

### Тестирование:
1. Напишите `/start` основному боту
2. Проверьте уведомление от бота уведомлений
3. Нажмите "Открыть рулетку"
4. Проверьте второе уведомление

## 🎉 ВСЕ ФАЙЛЫ ГОТОВЫ К ЗАГРУЗКЕ!

Просто загрузите папки на GitHub и создайте проекты на Railway с указанными переменными.