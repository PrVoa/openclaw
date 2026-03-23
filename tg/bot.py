import os
import logging
import asyncio
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

load_dotenv()

logger = logging.getLogger(__name__)

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

PAUSE_FLAG = os.path.join(os.path.dirname(__file__), "..", "data", "pause.txt")

_application = None


def _get_application():
    global _application
    if _application is None:
        if not TELEGRAM_BOT_TOKEN:
            raise ValueError("TELEGRAM_BOT_TOKEN is not set.")
        _application = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
        _application.add_handler(CommandHandler("status", _cmd_status))
        _application.add_handler(CommandHandler("pause", _cmd_pause))
        _application.add_handler(CommandHandler("resume", _cmd_resume))
    return _application


async def _cmd_status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    from agent.brain import think
    try:
        reply = think("Donne moi ton statut actuel")
        await update.message.reply_text(reply)
    except Exception as e:
        logger.error(f"/status command error: {e}")
        await update.message.reply_text(f"Erreur lors de la récupération du statut : {e}")


async def _cmd_pause(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    flag_path = os.path.abspath(PAUSE_FLAG)
    os.makedirs(os.path.dirname(flag_path), exist_ok=True)
    with open(flag_path, "w") as f:
        f.write("paused")
    logger.info("OpenClaw paused via /pause command.")
    await update.message.reply_text("OpenClaw mis en pause ⏸️")


async def _cmd_resume(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    flag_path = os.path.abspath(PAUSE_FLAG)
    if os.path.exists(flag_path):
        os.remove(flag_path)
        logger.info("OpenClaw resumed via /resume command.")
        await update.message.reply_text("OpenClaw repris ▶️")
    else:
        await update.message.reply_text("OpenClaw n'était pas en pause.")


def send_message(text: str) -> None:
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        logger.warning("Telegram credentials not set. Skipping send_message.")
        return
    try:
        import telegram
        async def _send():
            bot = telegram.Bot(token=TELEGRAM_BOT_TOKEN)
            await bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=text)
        asyncio.run(_send())
        logger.info(f"Telegram message sent: {text[:60]}...")
    except Exception as e:
        logger.error(f"Failed to send Telegram message: {e}")


def start_polling() -> None:
    app = _get_application()
    logger.info("Starting Telegram bot polling...")
    app.run_polling(stop_signals=None)
