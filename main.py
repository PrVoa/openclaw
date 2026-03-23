import os
import logging
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# Setup logging
LOG_DIR = os.path.join(os.path.dirname(__file__), "data", "logs")
os.makedirs(LOG_DIR, exist_ok=True)
log_filename = os.path.join(LOG_DIR, f"openclaw_{datetime.now().strftime('%Y-%m-%d')}.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    handlers=[
        logging.FileHandler(log_filename, encoding="utf-8"),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)


def main():
    from scheduler.jobs import create_scheduler
    from tg.bot import send_message, start_polling
    import threading

    logger.info("Starting OpenClaw...")

    # Start scheduler
    scheduler = create_scheduler()
    scheduler.start()
    logger.info("Scheduler started.")

    # Send startup Telegram notification
    send_message("OpenClaw démarré ✅")

    # Start Telegram bot in a separate thread
    bot_thread = threading.Thread(target=start_polling, daemon=True)
    bot_thread.start()
    logger.info("Telegram bot polling started.")

    # Keep main thread alive
    try:
        bot_thread.join()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Shutting down OpenClaw...")
        scheduler.shutdown()
        logger.info("OpenClaw stopped.")


if __name__ == "__main__":
    main()
