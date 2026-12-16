
import smtplib
import os
from dotenv import load_dotenv
from email.message import EmailMessage

load_dotenv()

sender = os.getenv("SENDER_EMAIL")
password = os.getenv("APP_PASSWORD")

msg = EmailMessage()
msg["Subject"] = "Event Registration Test"
msg["From"] = sender
msg["To"] = sender

msg.set_content("Hello! Testing Gmail connection.")

try:
    print("Connecting to Gmail...")

    with smtplib.SMTP_SSL(
        "smtp.gmail.com", 465, timeout=30
    ) as server:

        print("Connection successful!")
        print("Logging in...")

        server.login(sender, password)

        print("Login successful!")

        server.send_message(msg)

        print("Email sent successfully!")

except Exception as e:
    print("Error:", type(e).__name__, str(e))
