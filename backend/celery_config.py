from celery import Celery
from celery.schedules import crontab

# Create Celery Application
celery = Celery(

    "trekking",

    broker="redis://localhost:6379/0",

    backend="redis://localhost:6379/0"

)

# Celery Configuration
celery.conf.update(

    timezone="Asia/Kolkata",

    enable_utc=False

)

# Scheduled Tasks
celery.conf.beat_schedule = {

    # Daily Reminder
    "daily-reminder": {

        "task": "tasks.send_daily_reminder",

        "schedule": crontab(
            hour=9,
            minute=0
        )

    },

    # Monthly Report
    "monthly-report": {

        "task": "tasks.generate_monthly_report",

        "schedule": crontab(
            day_of_month=1,
            hour=8,
            minute=0
        )

    }

}