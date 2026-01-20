import logging
import random
import os
from datetime import datetime

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

from config import TOKEN
from recommendations_data import RECOMMENDATIONS, ENCOURAGEMENTS

# ==================== НАСТРОЙКА ЛОГИРОВАНИЯ ====================
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", 
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ==================== ФУНКЦИИ БОТА ====================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /start"""
    user = update.effective_user
    
    welcome_text = (
        f"Привет, {user.first_name}! 👋\n\n"
        "Я — **Бот Позитивных Рекомендаций**! 🎯\n\n"
        "Каждый день я предлагаю маленькие шаги, "
        "которые могут сделать ваш день ярче!\n\n"
        "✨ *Что я умею:*\n"
        "• Давать случайные рекомендации\n"
        "• Поддерживать в трудный момент\n"
        "• Напоминать о простых радостях\n\n"
        "Используйте кнопки ниже или напишите 'рекомендация'!"
    )
    
    # Создаем клавиатуру с кнопками (ДОБАВИЛИ СПРАВКУ)
    keyboard = [
        ["✨ Получить рекомендацию"],
        ["📖 Справка", "ℹ️ О боте"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    await update.message.reply_text(
        welcome_text, 
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )
    
    logger.info(f"Пользователь {user.id} запустил бота")


async def get_recommendation(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Выдает случайную позитивную рекомендацию"""
    user = update.effective_user
    now = datetime.now()
    
    # Определяем время суток
    if 5 <= now.hour < 12:
        greeting = "Доброе утро! 🌅"
    elif 12 <= now.hour < 18:
        greeting = "Прекрасного дня! ☀️"
    elif 18 <= now.hour < 23:
        greeting = "Приятного вечера! 🌙"
    else:
        greeting = "Спокойной ночи! 🌃"
    
    # Выбираем случайную рекомендацию
    recommendation = random.choice(RECOMMENDATIONS)
    encouragement = random.choice(ENCOURAGEMENTS)
    
    response = (
        f"{greeting}\n\n"
        f"🎯 **Рекомендация для вас, {user.first_name}:**\n\n"
        f"💡 {recommendation}\n\n"
        f"⭐ {encouragement}\n\n"
        f"_Хотите ещё? Просто напишите 'ещё' или нажмите кнопку!_"
    )
    
    await update.message.reply_text(response, parse_mode='Markdown')
    logger.info(f"Пользователь {user.id} получил рекомендацию")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /help и кнопки 'Справка'"""
    help_text = (
        "📖 *Справка по боту*\n\n"
        
        "✨ *Основные команды:*\n"
        "• /start – начать общение с ботом\n"
        "• /recommendation – получить случайную рекомендацию\n"
        "• /help – эта справка\n\n"
        
        "🎯 *Как получить рекомендацию:*\n"
        "1. Нажмите кнопку '✨ Получить рекомендацию'\n"
        "2. Напишите: 'рекомендация', 'совет', 'ещё'\n"
        "3. Используйте команду /recommendation\n\n"
        
        "💬 *Бот понимает:*\n"
        "• 'рекомендация', 'совет', 'дай совет'\n"
        "• 'ещё', 'хочу ещё', 'дай ещё'\n"
        "• 'скучно', 'грустно', 'устал(а)'\n"
        "• 'что делать', 'подскажи', 'помоги'\n"
        "• 'спасибо', 'благодарю'\n"
        "• 'привет', 'здравствуй'\n\n"
        
        "ℹ️ *О боте:*\n"
        "Я создан, чтобы делиться позитивными рекомендациями, "
        "которые могут сделать ваш день немного лучше.\n\n"
        
        "🌈 *Помните:* Каждая рекомендация – маленький шаг "
        "к большому счастью!"
    )
    
    # Клавиатура для быстрого доступа после справки
    keyboard = [
        ["✨ Получить рекомендацию сейчас"],
        ["ℹ️ О боте"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    await update.message.reply_text(
        help_text, 
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )
    logger.info(f"Пользователь {update.effective_user.id} запросил справку")


async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Информация о боте"""
    about_text = (
        "ℹ️ *О боте*\n\n"
        
        "🤖 *Бот Позитивных Рекомендаций*\n\n"
        
        "💡 *Идея:*\n"
        "Помогать людям находить маленькие радости "
        "и делать осознанные шаги к счастливой жизни "
        "каждый день.\n\n"
        
        "✨ *Философия:*\n"
        "Большие изменения начинаются с маленьких шагов. "
        "Даже самая маленькая позитивная привычка "
        "может изменить ваш день к лучшему.\n\n"
        
        "🎯 *Что вы получите:*\n"
        "• Простые и выполнимые рекомендации\n"
        "• Поддержку в трудный момент\n"
        "• Напоминание о важности заботы о себе\n"
        "• Маленькие радости для каждого дня\n\n"
        
        "🌟 *Помните:* Вы заслуживаете счастья каждый день!\n\n"
        "Используйте кнопку ниже, чтобы получить первую рекомендацию!"
    )
    
    # Клавиатура после информации о боте
    keyboard = [["✨ Получить мою первую рекомендацию!"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    await update.message.reply_text(
        about_text, 
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик всех текстовых сообщений"""
    text = update.message.text.lower()
    user = update.effective_user
    
    # Ключевые слова для выдачи рекомендации
    recommendation_triggers = [
        "рекомендация", "совет", "рекомендацию", "что делать", 
        "еще", "ещё", "дай", "хочу", "подскажи", "помоги", 
        "скучно", "грустно", "устал", "устала", "нет настроения",
        "✨ получить рекомендацию", 
        "✨ получить рекомендацию сейчас",
        "✨ получить мою первую рекомендацию!",
        "🎯 получить рекомендацию"
    ]
    
    # Ключевые слова для справки
    help_triggers = [
        "справка", "помощь", "help", "как пользоваться",
        "что ты умеешь", "что можешь", "команды",
        "📖 справка"
    ]
    
    # Ключевые слова для информации о боте
    about_triggers = [
        "о боте", "информация", "инфо", "кто ты",
        "расскажи о себе", "что ты такое",
        "ℹ️ о боте"
    ]
    
    # Проверяем триггеры
    if any(trigger in text for trigger in recommendation_triggers):
        await get_recommendation(update, context)
    
    elif any(trigger in text for trigger in help_triggers):
        await help_command(update, context)
    
    elif any(trigger in text for trigger in about_triggers):
        await about_command(update, context)
    
    elif "спасибо" in text or "благодар" in text or "thanks" in text:
        thanks_responses = [
            "Всегда рад помочь! 😊",
            "Пожалуйста! Обращайтесь ещё! ✨",
            "И вам спасибо за обращение! 🌟",
            "Рад был помочь! Хорошего дня! 💫"
        ]
        await update.message.reply_text(random.choice(thanks_responses))
    
    elif "привет" in text or "здравств" in text or "hello" in text or "hi" in text:
        await start(update, context)
    
    elif "пока" in text or "до свидан" in text or "bye" in text:
        goodbye_responses = [
            "До свидания! Возвращайтесь за новыми рекомендациями! 👋",
            "Пока! Желаю вам прекрасного дня! 🌈",
            "До встречи! Помните - каждый день это новая возможность! ✨"
        ]
        await update.message.reply_text(random.choice(goodbye_responses))
    
    else:
        # На любое другое сообщение предлагаем помощь
        prompt = (
            f"Я понимаю, вы написали: '{update.message.text}'\n\n"
            f"Я могу:\n"
            f"• Дать позитивную рекомендацию 🌟\n"
            f"• Рассказать о себе ℹ️\n"
            f"• Показать справку 📖\n\n"
            f"Напишите 'рекомендация' или выберите действие ниже!"
        )
        
        keyboard = [
            ["✨ Получить рекомендацию"],
            ["📖 Справка", "ℹ️ О боте"]
        ]
        reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
        
        await update.message.reply_text(prompt, reply_markup=reply_markup)
        
        logger.info(f"Пользователь {user.id} отправил непонятное сообщение: {text}")


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик ошибок с позитивным сообщением"""
    logger.error(f"Ошибка: {context.error}", exc_info=True)
    
    if update and update.effective_message:
        error_responses = [
            "Ой, что-то пошло не так! Давайте попробуем ещё раз! 🌈",
            "Небольшая техническая пауза... Попробуйте другую команду! ✨",
            "Даже у ботов бывают дни... Пожалуйста, попробуйте снова! 😊"
        ]
        
        keyboard = [["✨ Получить рекомендацию"], ["📖 Справка"]]
        reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
        
        await update.effective_message.reply_text(
            random.choice(error_responses),
            reply_markup=reply_markup
        )


# ==================== ЗАПУСК БОТА ====================

def main() -> None:
    """Основная функция запуска бота"""
    
    if not TOKEN:
        print("❌ КРИТИЧЕСКАЯ ОШИБКА: TELEGRAM_BOT_TOKEN не найден!")
        print("📁 Проверьте файл .env в папке:", os.getcwd())
        print("💡 Пример содержимого .env:")
        print("TELEGRAM_BOT_TOKEN=7123456789:AAHdqTcvCH1vGWJxfSeofSAs0K5PALDsaw")
        return
    
    try:
        print("=" * 60)
        print("🤖 ЗАПУСК БОТА ПОЗИТИВНЫХ РЕКОМЕНДАЦИЙ")
        print("=" * 60)
        print(f"✅ Токен загружен: {TOKEN[:15]}...")
        print(f"📁 Папка: {os.getcwd()}")
        print(f"📚 Рекомендаций в базе: {len(RECOMMENDATIONS)}")
        print(f"💫 Фраз поддержки: {len(ENCOURAGEMENTS)}")
        print("=" * 60)
        
        # Создаем приложение
        application = Application.builder().token(TOKEN).build()
        
        # Регистрируем обработчики команд
        application.add_handler(CommandHandler("start", start))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CommandHandler("recommendation", get_recommendation))
        application.add_handler(CommandHandler("about", about_command))
        
        # Обработчик текстовых сообщений
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
        
        # Обработчик ошибок
        application.add_error_handler(error_handler)
        
        print("\n🚀 Бот успешно запущен и готов к работе!")
        print("📱 Откройте Telegram и найдите вашего бота")
        print("✨ Отправьте /start для начала работы")
        print("📖 Или сразу /help для справки")
        print("=" * 60 + "\n")
        
        # Запускаем бота
        application.run_polling(allowed_updates=Update.ALL_TYPES)
        
    except Exception as e:
        print(f"\n❌ ОШИБКА ПРИ ЗАПУСКЕ: {e}")
        print("\n🔧 Проверьте:")
        print("1. Правильность токена в .env файле")
        print("2. Наличие интернет-подключения")
        print("3. Установлены ли все библиотеки")
        print("\n💡 Попробуйте: pip install python-telegram-bot python-dotenv")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
