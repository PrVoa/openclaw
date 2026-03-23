import os
import logging
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

logger = logging.getLogger(__name__)

PAUSE_FLAG = os.path.join(os.path.dirname(__file__), "..", "data", "pause.txt")


def _is_paused() -> bool:
    return os.path.exists(os.path.abspath(PAUSE_FLAG))


def _daily_report():
    from agent.brain import think
    from tg.bot import send_message
    logger.info("Running daily report job...")
    try:
        report = think("Rédige ton rapport quotidien")
        send_message(f"📊 Rapport quotidien :\n\n{report}")
    except Exception as e:
        logger.error(f"Daily report job failed: {e}")


def _weekly_report():
    from agent.brain import think
    from tg.bot import send_message
    logger.info("Running weekly report job...")
    try:
        report = think("Rédige ton rapport hebdomadaire détaillé")
        send_message(f"📈 Rapport hebdomadaire :\n\n{report}")
    except Exception as e:
        logger.error(f"Weekly report job failed: {e}")


def _main_loop():
    from agent.brain import think
    from tg.bot import send_message
    if _is_paused():
        logger.info("Main loop skipped (paused).")
        return
    logger.info("Running main loop job...")
    try:
        result = think("Analyse la situation actuelle et détermine la prochaine action prioritaire à effectuer.")
        send_message(f"🔄 Boucle principale :\n\n{result}")
    except Exception as e:
        logger.error(f"Main loop job failed: {e}")


def create_scheduler() -> BackgroundScheduler:
    scheduler = BackgroundScheduler()

    # Daily report at 20:00
    scheduler.add_job(
        _daily_report,
        trigger=CronTrigger(hour=20, minute=0),
        id="daily_report",
        name="Daily Report",
        replace_existing=True,
    )

    # Weekly report every Sunday at 19:00
    scheduler.add_job(
        _weekly_report,
        trigger=CronTrigger(day_of_week="sun", hour=19, minute=0),
        id="weekly_report",
        name="Weekly Report",
        replace_existing=True,
    )

    # Main loop every 30 minutes
    scheduler.add_job(
        _main_loop,
        trigger=CronTrigger(minute="*/30"),
        id="main_loop",
        name="Main Loop",
        replace_existing=True,
    )

    return scheduler
