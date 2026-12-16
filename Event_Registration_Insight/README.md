
# Event Registration Insight

## Project Description
Event Registration Insight is a Python-based application that helps manage event registrations and analyze participant information.

It stores participant details in a CSV file, sends email confirmations, and displays registration analytics through an interactive Streamlit dashboard.

## Features
- Participant registration
- Email confirmation using Gmail SMTP
- CSV data storage
- Duplicate registration prevention
- Input validation
- Interactive dashboard
- Search and filter participants
- Bar chart and pie chart visualization
- Automatic registration insights
- CSV download
- Dashboard data refresh

## Technologies Used
- Python
- Streamlit
- Pandas
- Matplotlib
- CSV
- SMTP
- Python-dotenv

## Project Structure

Event_Registration_Insight/
|
|-- app.py
|-- registration.py
|-- analysis.py
|-- charts.py
|-- test_email.py
|-- test_env.py
|-- registrations.csv
|-- .env
|-- .gitignore
|-- README.md

## Installation

Install the required libraries:

```bash
python -m pip install streamlit pandas matplotlib python-dotenv
```

## How to Run

### Step 1: Register Participants

```bash
python registration.py
```

### Step 2: Start Dashboard

```bash
python -m streamlit run app.py
```

### Step 3: Open Dashboard

Streamlit opens the dashboard in your browser.

## Email Configuration

Create a `.env` file with:

```text
SENDER_EMAIL=yourgmail@gmail.com
APP_PASSWORD=your_google_app_password
```

Never upload your `.env` file to GitHub.

## Output

The dashboard provides:
- Total registrations
- Unique participants
- Popular events
- Event-wise charts
- Automatic insights
- Search and filtering
- CSV download

## Future Enhancements
- Admin login
- Advanced analytics
- Database integration
- Improved dashboard design
- AI-powered event recommendations

## Author
Python Project

## Project Screenshots

### 1. Dashboard Overview
![Dashboard](Event_Registration_Insight/screenshots/Dashboard.png)

### 2. Event Analytics Charts
![Charts](Event_Registration_Insight/screenshots/charts.png)

### 3. AI-Style Insights
![Insights](Event_Registration_Insight/screenshots/Insights.png)

### 4. Registration Data
![Registration](Event_Registration_Insight/screenshots/Registration.png)