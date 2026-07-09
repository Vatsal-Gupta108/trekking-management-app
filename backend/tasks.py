from datetime import datetime, date
import os
import csv
from celery_config import celery

from app import app as flask_app
from controllers.database import db
from controllers.models import (User, Booking, Notification, Trek, StaffProfile)


def send_email(recipient, subject, body, html=None):
    from app import mail
    from flask_mail import Message
    msg = Message(subject=subject, recipients=[recipient], body=body, html=html)
    try:
        mail.send(msg)
        print(f"Sent email to {recipient}")
    except Exception as e:
        print(f"Error sending email to {recipient}: {e}")


def dispatch_notification(user, subject, text_body, html_body=None):
    # Send via standard email
    send_email(user.email, subject, text_body, html=html_body)
    
    # (Future Google Chat Webhook Integration)
    # webhook_url = "https://chat.googleapis.com/v1/spaces/..."
    # send_gchat_message(webhook_url, text_body)


@celery.task
def send_daily_reminder():
    """
    Daily reminder sent to every active user with upcoming booked treks.
    """
    with flask_app.app_context():
        users = User.query.filter_by(active=True).all()
        today = date.today()

        for user in users:
            bookings = Booking.query.filter_by(user_id=user.id, status="Booked").all()
            upcoming_treks = []

            for b in bookings:
                if b.trek:
                    # An upcoming trek has a start date in the future or not yet set
                    if b.trek.start_date is None or b.trek.start_date >= today:
                        upcoming_treks.append(b.trek)

            if upcoming_treks:
                trek_details = ""
                for trek in upcoming_treks:
                    start_str = trek.start_date.strftime("%Y-%m-%d") if trek.start_date else "To Be Decided"
                    trek_details += (
                        f"- Trek Name: {trek.name}\n"
                        f"  Start Date: {start_str}\n"
                        f"  Location: {trek.location}\n"
                        f"  Instructions: {trek.description or 'None'}\n\n"
                    )

                subject = "Daily Reminder: Your Upcoming Treks"
                body = (
                    f"Hello {user.name},\n\n"
                    f"Here is your daily reminder for your upcoming booked treks:\n\n"
                    f"{trek_details}"
                    f"Have a great adventure!\n\n"
                    f"Trekking Management Team"
                )

                # Send via notification router
                dispatch_notification(user, subject, body)

                # Save DB notification
                notification = Notification(
                    user_id=user.id,
                    message=f"Reminder: You have {len(upcoming_treks)} upcoming trek(s) booked. Check your email for details."
                )
                db.session.add(notification)
        
        db.session.commit()
        return "Daily Reminders Dispatched"


@celery.task
def generate_monthly_report():
    """
    Generates monthly HTML booking report for the Admin.
    """
    with flask_app.app_context():
        total_treks = Trek.query.filter_by(status="Completed").count()
        total_bookings = Booking.query.count()
        
        # Calculate unique participants
        total_participants = db.session.query(Booking.user_id).distinct().count()

        # Get popular treks (group by trek and sort by booking counts)
        from sqlalchemy import func
        popular_trek_query = db.session.query(
            Trek.name, func.count(Booking.id).label("booking_count")
        ).join(Booking).group_by(Trek.id).order_by(db.desc("booking_count")).all()

        popular_treks_html = "<ul>"
        for name, count in popular_trek_query[:5]:  # Show top 5
            popular_treks_html += f"<li>{name} ({count} bookings)</li>"
        popular_treks_html += "</ul>"

        html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>Monthly Trekking Activity Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background-color: #f8f9fa; color: #333; }}
        .card {{ background: #fff; padding: 30px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); max-width: 600px; margin: 0 auto; }}
        h1 {{ color: #198754; text-align: center; }}
        .stat {{ font-size: 18px; margin: 15px 0; border-bottom: 1px solid #eee; padding-bottom: 10px; }}
        .highlight {{ font-weight: bold; color: #0d6efd; }}
    </style>
</head>
<body>
    <div class="card">
        <h1>Monthly Trekking Activity Report</h1>
        <p style="text-align: center; color: #666;">Generated on {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        
        <div class="stat">Total Conducted Treks: <span class="highlight">{total_treks}</span></div>
        <div class="stat">Total Bookings: <span class="highlight">{total_bookings}</span></div>
        <div class="stat">Total Participants (Unique): <span class="highlight">{total_participants}</span></div>
        <div class="stat">Most Popular Treks:</div>
        {popular_treks_html or "<p>No bookings yet</p>"}
    </div>
</body>
</html>
"""

        export_dir = os.path.join(flask_app.root_path, "static", "exports")
        os.makedirs(export_dir, exist_ok=True)
        file_path = os.path.join(export_dir, "monthly_report.html")

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(html_content)

        # Notify Admin
        admin = User.query.filter(User.roles.any(name="Admin")).first()
        if admin:
            # Email the HTML report to admin
            subject = "Monthly Trekking Activity Report"
            body = "Please see the attached HTML report for the monthly trekking activities."
            send_email(admin.email, subject, body, html=html_content)

            # Create notification
            notification = Notification(
                user_id=admin.id,
                message="Monthly Trekking Report has been emailed to you and is ready. View it here: http://127.0.0.1:5000/static/exports/monthly_report.html"
            )
            db.session.add(notification)
            db.session.commit()

        print("Monthly Activity HTML Report Generated and Emailed")
        return "Monthly Report Generated"


@celery.task
def export_bookings_csv(user_id):
    """
    Asynchronously export user booking history to CSV and notify user.
    """
    with flask_app.app_context():
        bookings = Booking.query.filter_by(user_id=user_id).all()

        export_dir = os.path.join(flask_app.root_path, "static", "exports")
        os.makedirs(export_dir, exist_ok=True)
        file_path = os.path.join(export_dir, f"booking_history_{user_id}.csv")

        with open(file_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Booking ID", "User ID", "Trek Name", "Location", "Booking Status", "Trek Start Date", "Trek End Date", "Booking Date"])

            for booking in bookings:
                start_date_str = booking.trek.start_date.strftime("%Y-%m-%d") if (booking.trek and booking.trek.start_date) else ""
                end_date_str = booking.trek.end_date.strftime("%Y-%m-%d") if (booking.trek and booking.trek.end_date) else ""
                writer.writerow([
                    booking.id,
                    booking.user_id,
                    booking.trek.name if booking.trek else "Unknown Trek",
                    booking.trek.location if booking.trek else "Unknown Location",
                    booking.status,
                    start_date_str,
                    end_date_str,
                    booking.booking_date.strftime("%Y-%m-%d %H:%M:%S") if booking.booking_date else ""
                ])

        notification = Notification(
            user_id=user_id,
            message=f"Your booking history export is ready. Download here: http://127.0.0.1:5000/static/exports/booking_history_{user_id}.csv"
        )

        db.session.add(notification)
        db.session.commit()

        return f"Export completed for user {user_id}"


@celery.task
def export_all_bookings_csv(admin_user_id):
    """
    Asynchronously export all system bookings to CSV and notify admin.
    """
    with flask_app.app_context():
        bookings = Booking.query.all()

        export_dir = os.path.join(flask_app.root_path, "static", "exports")
        os.makedirs(export_dir, exist_ok=True)
        file_path = os.path.join(export_dir, "all_bookings.csv")

        with open(file_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Booking ID", "User ID", "User Name", "Trek Name", "Location", "Booking Status", "Trek Start Date", "Trek End Date", "Booking Date"])

            for booking in bookings:
                start_date_str = booking.trek.start_date.strftime("%Y-%m-%d") if (booking.trek and booking.trek.start_date) else ""
                end_date_str = booking.trek.end_date.strftime("%Y-%m-%d") if (booking.trek and booking.trek.end_date) else ""
                writer.writerow([
                    booking.id,
                    booking.user_id,
                    booking.user.name if booking.user else "Unknown User",
                    booking.trek.name if booking.trek else "Unknown Trek",
                    booking.trek.location if booking.trek else "Unknown Location",
                    booking.status,
                    start_date_str,
                    end_date_str,
                    booking.booking_date.strftime("%Y-%m-%d %H:%M:%S") if booking.booking_date else ""
                ])

        notification = Notification(
            user_id=admin_user_id,
            message=f"All bookings export is ready. Download here: http://127.0.0.1:5000/static/exports/all_bookings.csv"
        )

        db.session.add(notification)
        db.session.commit()

        return "Export completed for admin"


@celery.task
def export_trek_participants_csv(trek_id, staff_user_id):
    """
    Asynchronously export participant roster of a trek to CSV and notify staff.
    """
    with flask_app.app_context():
        bookings = Booking.query.filter_by(trek_id=trek_id).all()
        trek = Trek.query.get(trek_id)
        trek_name = trek.name if trek else f"Trek_{trek_id}"

        export_dir = os.path.join(flask_app.root_path, "static", "exports")
        os.makedirs(export_dir, exist_ok=True)
        file_path = os.path.join(export_dir, f"trek_{trek_id}_participants.csv")

        with open(file_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Booking ID", "User ID", "Participant Name", "Participant Email", "Booking Status", "Booking Date"])

            for booking in bookings:
                writer.writerow([
                    booking.id,
                    booking.user_id,
                    booking.user.name if booking.user else "Unknown User",
                    booking.user.email if booking.user else "Unknown Email",
                    booking.status,
                    booking.booking_date.strftime("%Y-%m-%d %H:%M:%S") if booking.booking_date else ""
                ])

        notification = Notification(
            user_id=staff_user_id,
            message=f"Participant list for {trek_name} is ready. Download here: http://127.0.0.1:5000/static/exports/trek_{trek_id}_participants.csv"
        )

        db.session.add(notification)
        db.session.commit()

        return f"Export completed for staff on trek {trek_id}"