
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Get Gmail details
sender_email = os.getenv("SENDER_EMAIL")
app_password = os.getenv("APP_PASSWORD")

# Check credentials
if sender_email and app_password:
    print("Gmail credentials loaded successfully!")
else:
    print("Credentials not found!")
