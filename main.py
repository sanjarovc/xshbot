"""Trading signal Telegram bot uchun kirish nuqtasi.

Ishga tushirish:
    1. .env.example faylini .env qilib nusxalang va BOT_TOKEN,
       TWELVE_DATA_API_KEY qiymatlarini kiriting.
    2. pip install -r requirements.txt
    3. python main.py
"""

import logging
import os

from dotenv import load_dotenv
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters

from app.handlers import start, help_command, on_callback, on_text, check_alerts

load_dotenv()

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def main():
    bot_token = os.environ.get("BOT_TOKEN")
    if not bot_token:
        raise RuntimeError(
            "BOT_TOKEN topilmadi. .env faylini yarating va BOT_TOKEN qiymatini kiriting "
            "(BotFather'dan olinadi: @BotFather -> /newbot)."
        )

    if not os.environ.get("TWELVE_DATA_API_KEY"):
        logger.warning(
            "TWELVE_DATA_API_KEY sozlanmagan — 'Signal olish' va 'Bozor holati' "
            "bo'limlari ishlamaydi. https://twelvedata.com/ dan bepul kalit oling."
        )

    application = Application.builder().token(bot_token).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(on_callback))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_text))

    # Narx ogohlantirishlarini har 2 daqiqada tekshiradi
    if application.job_queue is not None:
        application.job_queue.run_repeating(check_alerts, interval=120, first=15)
    else:
        logger.warning(
            "JobQueue mavjud emas — narx ogohlantirish funksiyasi ishlamaydi. "
            "'pip install \"python-telegram-bot[job-queue]\"' ni bajaring."
        )

    logger.info("Bot ishga tushdi...")
    application.run_polling(allowed_updates=["message", "callback_query"])


if __name__ == "__main__":
    main()
