
# Event Registration Insight & Mailer

## Project Overview
Event Registration Insight is a Python-based application that analyzes event registration data and generates AI-powered email drafts and HOD reports using Groq AI.

## Problem Statement
Managing event registrations and analyzing attendance manually can be time-consuming. This project helps organize registration data and understand event participation.

## Technologies Used
- Python
- Streamlit
- Pandas
- Matplotlib
- Groq AI
- CSV

## Dataset
The project uses a sample CSV dataset containing 120 synthetic registration records.

Columns:
- reg_id
- event_name
- department
- year_of_study
- registered_on
- attended
- feedback_score

## Key Features
1. CSV dataset upload and validation.
2. Event-wise and department-wise analysis.
3. Attendance rate calculation.
4. Average feedback calculation.
5. Interactive dashboard and charts.
6. AI-powered email draft generation.
7. HOD report generation.
8. Email placeholder filling.

## AI Workflow
1. User selects an email type.
2. Groq AI generates an email template.
3. The template contains {name} and {event} placeholders.
4. Python replaces placeholders with user-provided values.
5. The final email preview is displayed.

No emails are automatically sent.

## Responsible AI
- No real email addresses are sent to the AI model.
- API key is stored securely in environment variables or Streamlit Secrets.
- Sample dataset contains synthetic data.
- AI-generated content is shown for review before use.

## Model
Groq API with the configured model: openai/gpt-oss-20b

## Testing
Refer to test-log.md for test cases and results.

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py

## Project Repository
https://github.com/Tejaswinibokam/Event_Registration_Insight

## Live Demo

Streamlit App: https://event-registration-insight.streamlit.app/

## GitHub Repository

https://github.com/Tejaswinibokam/Event_Registration_Insight