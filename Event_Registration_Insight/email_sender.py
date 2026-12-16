import smtplib
import os
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

def send_confirmation_email(name, receiver_email, event):

    sender_email = os.getenv("SENDER_EMAIL")
    app_password = os.getenv("APP_PASSWORD")

    if not sender_email or not app_password:
        return False, "Email credentials are missing."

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

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, app_password)
            server.send_message(msg)

        return True, "Confirmation email sent successfully!"

    except Exception as e:
        return False, str(e)