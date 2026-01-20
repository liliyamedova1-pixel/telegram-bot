import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

# Проверка токена при запуске
if __name__ == "__main__":
    if TOKEN:
        print(f"✅ Токен загружен (первые 15 символов): {TOKEN[:15]}...")
    else:
        print("❌ Ошибка: TELEGRAM_BOT_TOKEN не найден в .env файле!")