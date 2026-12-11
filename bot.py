
import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я Pocket Signal AI 5M.\n\n"
        "Система запускается.\n"
        "Доступные команды:\n"
        "/start — запуск\n"
        "/help — помощь\n"
        "/status — состояние бота\n"
        "/signals — состояние анализа"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Pocket Signal AI 5M\n"
        "Forex и OTC — отдельные модули.\n"
        "Анализ: EMA 20/50/200, RSI и свечи.\n"
        "Сигналы пока находятся в разработке."
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Telegram-бот запущен.\n"
        "Подключение рыночных данных: ожидает настройки.\n"
        "Автоматические ставки: отключены."
    )


async def signals(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Аналитический модуль пока настраивается.\n"
        "Сигналы появятся после проверки источника котировок."
    )


def main():
    if not TOKEN:
        raise RuntimeError("Не задан TELEGRAM_BOT_TOKEN")

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("signals", signals))

    logging.info("Pocket Signal AI 5M запущен")
    app.run_polling()


if __name__ == "__main__":
    main()
