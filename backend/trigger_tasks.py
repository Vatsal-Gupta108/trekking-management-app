from app import app
from tasks import send_daily_reminder, generate_monthly_report

if __name__ == "__main__":
    print("Initializing Flask App Context...")
    with app.app_context():
        print("\n1. Triggering Daily Reminders Task...")
        result_reminder = send_daily_reminder()
        print(f"Result: {result_reminder}")

        print("\n2. Triggering Monthly Activity Report Task...")
        result_report = generate_monthly_report()
        print(f"Result: {result_report}")
        print("\nDone! Check MailHog or your database notifications to see the output.")
