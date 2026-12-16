
import csv
import os
import smtplib
from dotenv import load_dotenv
from email.message import EmailMessage

load_dotenv()

sender = os.getenv("SENDER_EMAIL")
password = os.getenv("APP_PASSWORD")

file_name = "registrations.csv"

# Get participant details
name = input("Enter your name: ").strip()
email = input("Enter your email: ").strip()
event = input("Enter event name: ").strip()

# Validate empty fields
if not name or not email or not event:
    print("Error: All fields are required!")

# Validate email
elif email.count("@") != 1 or "." not in email.split("@")[-1]:
    print("Error: Please enter a valid email!")

else:
    duplicate = False

    # Check existing registrations
    if os.path.exists(file_name) and os.path.getsize(file_name) > 0:

        with open(file_name, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                old_email = (row.get("Email") or "").strip().lower()
                old_event = (row.get("Event") or "").strip().lower()

                if old_email == email.lower() and old_event == event.lower():
                    duplicate = True
                    break

    # Prevent duplicate registration
    if duplicate:
        print("You are already registered for this event!")

    else:
        # Save registration
        file_exists = (
            os.path.exists(file_name)
            and os.path.getsize(file_name) > 0
        )

        with open(file_name, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow(["Name", "Email", "Event"])

            writer.writerow([name, email, event])

        print("Registration saved successfully!")

        # Send confirmation email
        try:
            if not sender or not password:
                raise ValueError("Gmail credentials missing in .env")

            msg = EmailMessage()
            msg["Subject"] = "Event Registration Confirmation"
            msg["From"] = sender
            msg["To"] = email

            msg.set_content(
                f"Hello {name}!\n\n"
                f"Your registration for {event} is successful.\n"
                "Thank you for registering!"
            )

            print("Connecting to Gmail...")

            with smtplib.SMTP_SSL(
                "smtp.gmail.com", 465, timeout=30
            ) as server:

                server.login(sender, password)
                server.send_message(msg)

            print("Confirmation email sent successfully!")

        except Exception as e:
            print("Email error:", e)
