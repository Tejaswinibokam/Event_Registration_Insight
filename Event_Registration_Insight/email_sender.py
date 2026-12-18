import smtplib
import os
from email.message import EmailMessage
from dotenv import load_dotenv

# Load credentials from .env file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))


def send_confirmation_email(name, receiver_email, event):

    sender_email = os.getenv("SENDER_EMAIL")
    app_password = os.getenv("APP_PASSWORD")

    if not sender_email or not app_password:
        return False, "Email credentials are missing. Check your .env file."

    try:
        msg = EmailMessage()

        msg["Subject"] = "Event Registration Confirmation"
        msg["From"] = sender_email
        msg["To"] = receiver_email

        msg.set_content(f"""
Hello {name},

Your registration was successful!

Event Name: {event}

Thank you for registering.

Regards,
Event Registration Team
""")

        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as server:
            server.login(sender_email, app_password.replace(" ", ""))
            server.send_message(msg)

        return True, "Confirmation email sent successfully!"

    except Exception as e:
        return False, str(e)