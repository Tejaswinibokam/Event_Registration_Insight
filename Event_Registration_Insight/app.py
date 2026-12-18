
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import date
from dotenv import load_dotenv
from groq import Groq

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="Event Registration Insight",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Event Registration Insight")

# -----------------------------
# FILE CONFIGURATION
# -----------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
CSV_FILE = os.path.join(DATA_DIR, "event_registrations.csv")

REQUIRED_COLUMNS = [
    "reg_id",
    "event_name",
    "department",
    "year_of_study",
    "registered_on",
    "attended",
    "feedback_score"
]

os.makedirs(DATA_DIR, exist_ok=True)

load_dotenv(os.path.join(BASE_DIR, ".env"))


# -----------------------------
# GROQ API
# -----------------------------

def get_groq_client():

    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return None

    return Groq(api_key=api_key)


def generate_ai_text(prompt):

    client = get_groq_client()

    if client is None:
        return None, "Groq API key not found. Check your .env file."

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5
        )

        result = response.choices[0].message.content

        if not result:
            return None, "AI returned an empty response."

        return result.strip(), None

    except Exception as e:
        return None, f"Groq API error: {e}"


# -----------------------------
# DATA FUNCTIONS
# -----------------------------

def load_data():

    if os.path.exists(CSV_FILE):
        try:
            return pd.read_csv(CSV_FILE)
        except Exception:
            return pd.DataFrame(columns=REQUIRED_COLUMNS)

    return pd.DataFrame(columns=REQUIRED_COLUMNS)


def validate_dataset(df):

    if df.empty:
        return False, "The uploaded CSV file is empty."

    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:
        return False, "Missing columns: " + ", ".join(missing)

    if df["reg_id"].duplicated().any():
        return False, "Duplicate registration IDs found."

    if not df["attended"].astype(str).str.lower().isin(
        ["yes", "no"]
    ).all():
        return False, "Attended column must contain Yes or No."

    try:
        years = pd.to_numeric(df["year_of_study"])
        if not years.isin([1, 2, 3, 4]).all():
            return False, "Year of study must be between 1 and 4."
    except Exception:
        return False, "Year of study must contain numbers."

    return True, "Dataset is valid."


def attendance_rate(data):

    if len(data) == 0:
        return 0

    attended_count = (
        data["attended"].astype(str).str.lower() == "yes"
    ).sum()

    return attended_count / len(data) * 100


def average_feedback(data):

    scores = pd.to_numeric(
        data["feedback_score"],
        errors="coerce"
    )

    return scores.mean()


def save_data(df):
    df.to_csv(CSV_FILE, index=False)


# -----------------------------
# SIDEBAR
# -----------------------------

page = st.sidebar.radio(
    "Navigation",
    [
        "Upload Dataset",
        "Register",
        "Search & Filter",
        "Dashboard",
        "AI Email Drafts",
        "HOD Report",
        "Registration Data"
    ]
)

df = load_data()


# -----------------------------
# PAGE 1: UPLOAD DATASET
# -----------------------------

if page == "Upload Dataset":

    st.header("📁 Upload Event Dataset")

    st.write("Upload your event registration CSV file.")

    uploaded_file = st.file_uploader(
        "Choose CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            new_df = pd.read_csv(uploaded_file)

            valid, message = validate_dataset(new_df)

            if valid:

                st.success(message)

                st.subheader("Dataset Preview")

                st.dataframe(
                    new_df,
                    use_container_width=True
                )

                if len(new_df) < 120:
                    st.warning(
                        "Assignment requires at least 120 records."
                    )

                if st.button("Upload and Continue"):

                    save_data(new_df)

                    st.success("Dataset uploaded successfully!")

                    st.rerun()

            else:
                st.error(message)

        except Exception as e:
            st.error(f"Unable to read CSV: {e}")

    if not df.empty:
        st.info(f"Current dataset contains {len(df)} records.")


# -----------------------------
# PAGE 2: REGISTRATION
# -----------------------------

elif page == "Register":

    st.header("📝 Event Registration")

    with st.form("registration_form"):

        event = st.text_input("Event Name")

        department = st.selectbox(
            "Department",
            ["CSE", "IT", "ECE", "EEE", "MECH", "Other"]
        )

        year = st.selectbox(
            "Year of Study",
            [1, 2, 3, 4]
        )

        attended = st.selectbox(
            "Attended",
            ["No", "Yes"]
        )

        feedback = st.selectbox(
            "Feedback Score",
            ["Not provided", "1", "2", "3", "4", "5"]
        )

        submit = st.form_submit_button("Register")

    if submit:

        if not event.strip():
            st.warning("Please enter an event name.")

        else:

            current_df = load_data()

            new_id = (
                pd.to_numeric(
                    current_df["reg_id"],
                    errors="coerce"
                ).max()
                if not current_df.empty else 0
            )

            if pd.isna(new_id):
                new_id = 0

            new_record = {
                "reg_id": int(new_id) + 1,
                "event_name": event.strip(),
                "department": department,
                "year_of_study": year,
                "registered_on": str(date.today()),
                "attended": attended,
                "feedback_score": (
                    "" if feedback == "Not provided"
                    else int(feedback)
                )
            }

            updated_df = pd.concat(
                [current_df, pd.DataFrame([new_record])],
                ignore_index=True
            )

            save_data(updated_df)

            st.success("Registration saved successfully!")

            st.rerun()


# -----------------------------
# PAGE 3: SEARCH AND FILTER
# -----------------------------

elif page == "Search & Filter":

    st.header("🔍 Search & Filter")

    if df.empty:
        st.info("Upload a dataset first.")

    else:

        event_list = sorted(
            df["event_name"].dropna().unique().tolist()
        )

        department_list = sorted(
            df["department"].dropna().unique().tolist()
        )

        selected_event = st.selectbox(
            "Select Event",
            ["All Events"] + event_list
        )

        selected_department = st.selectbox(
            "Select Department",
            ["All Departments"] + department_list
        )

        result = df.copy()

        if selected_event != "All Events":
            result = result[
                result["event_name"] == selected_event
            ]

        if selected_department != "All Departments":
            result = result[
                result["department"] == selected_department
            ]

        st.subheader("Search Results")

        st.dataframe(result, use_container_width=True)

        st.write("Total Results:", len(result))


# -----------------------------
# PAGE 4: DASHBOARD
# -----------------------------

elif page == "Dashboard":

    st.header("📈 Event Dashboard")

    if df.empty:
        st.info("Upload a dataset first.")

    else:

        total = len(df)

        attended_count = (
            df["attended"].astype(str).str.lower() == "yes"
        ).sum()

        events = df["event_name"].nunique()

        rate = attendance_rate(df)
        feedback = average_feedback(df)

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Registrations", total)
        c2.metric("Attended", int(attended_count))
        c3.metric("Attendance Rate", f"{rate:.2f}%")
        c4.metric(
            "Average Feedback",
            f"{feedback:.2f}" if pd.notna(feedback) else "N/A"
        )

        st.divider()

        st.subheader("Event-wise Performance")

        event_summary = df.groupby("event_name").agg(
            Registrations=("reg_id", "count"),
            Attended=(
                "attended",
                lambda x: (x.astype(str).str.lower() == "yes").sum()
            ),
            Average_Feedback=("feedback_score", "mean")
        )

        event_summary["Attendance_Rate"] = (
            event_summary["Attended"]
            / event_summary["Registrations"] * 100
        )

        st.dataframe(
            event_summary.round(2),
            use_container_width=True
        )

        st.subheader("Department-wise Performance")

        dept_summary = df.groupby("department").agg(
            Registrations=("reg_id", "count"),
            Average_Feedback=("feedback_score", "mean")
        )

        dept_summary["Attendance_Rate"] = (
            df.groupby("department")["attended"]
            .apply(
                lambda x: (
                    x.astype(str).str.lower() == "yes"
                ).mean() * 100
            )
        )

        st.dataframe(
            dept_summary.round(2),
            use_container_width=True
        )

        st.subheader("Registrations by Event")

        event_counts = df["event_name"].value_counts()

        fig, ax = plt.subplots()

        event_counts.plot(kind="bar", ax=ax)

        ax.set_xlabel("Event")
        ax.set_ylabel("Registrations")
        ax.set_title("Event Registration Count")

        plt.xticks(rotation=45)
        st.pyplot(fig)
        plt.close(fig)


# -----------------------------
# PAGE 5: AI EMAIL DRAFTS
# -----------------------------


elif page == "AI Email Drafts":

    st.header("🤖 AI-Powered Email Drafts")

    st.write("Generate personalized email templates using Groq AI.")

    email_type = st.selectbox(
        "Choose Email Type",
        [
            "Thank You Email",
            "We Missed You Email",
            "New Event Invitation"
        ]
    )

    if email_type == "Thank You Email":
        prompt = """
        Write a professional thank-you email for a participant.
        Use exactly {name} and {event}.
        Return only the email draft.
        """

    elif email_type == "We Missed You Email":
        prompt = """
        Write a polite email for a participant who missed an event.
        Use exactly {name} and {event}.
        Return only the email draft.
        """

    else:
        prompt = """
        Write an enthusiastic invitation for a new event.
        Use exactly {name} and {event}.
        Do not invent dates or locations.
        Return only the email draft.
        """

    if st.button("Generate Email Draft"):

        with st.spinner("Generating email..."):
            draft, error = generate_ai_text(prompt)

        if error:
            st.error(error)

        elif draft:
            if "{name}" not in draft or "{event}" not in draft:
                st.warning("Required placeholders are missing. Generate again.")

            else:
                st.session_state["email_draft"] = draft
                st.session_state["email_type"] = email_type
                st.success("Email draft generated!")

    if (
        st.session_state.get("email_draft")
        and st.session_state.get("email_type") == email_type
    ):

        draft = st.session_state["email_draft"]

        st.subheader("Email Template")

        st.text_area(
            "Original Email",
            value=draft,
            height=180
        )

        st.subheader("Fill Email Details")

        participant_name = st.text_input("Participant Name")

        event_name = st.text_input("Event Name")

        if st.button("Fill Placeholders"):

            if not participant_name.strip() or not event_name.strip():
                st.warning("Please enter both name and event.")

            else:
                filled_draft = (
                    draft.replace("{name}", participant_name.strip())
                    .replace("{event}", event_name.strip())
                )

                if "{name}" not in filled_draft and "{event}" not in filled_draft:
                    st.success("All placeholders filled successfully!")

                    st.text_area(
                        "Final Email Preview",
                        value=filled_draft,
                        height=200
                    )

                    st.info("No email has been sent. This is only a preview.")

                else:
                    st.error("Some placeholders are still missing.")


# -----------------------------
# PAGE 6: HOD REPORT
# -----------------------------

elif page == "HOD Report":

    st.header("📄 AI Event Report for HOD")

    if df.empty:

        st.info("Upload a dataset first.")

    else:

        total = len(df)

        attended_count = int(
            (
                df["attended"].astype(str).str.lower() == "yes"
            ).sum()
        )

        absent_count = total - attended_count

        rate = attendance_rate(df)
        feedback = average_feedback(df)

        event_counts = df["event_name"].value_counts()

        department_counts = df["department"].value_counts()

        prompt = f"""
        Write one professional paragraph as an event report
        for the Head of Department.

        Use only these calculated statistics:

        Total registrations: {total}
        Total attended: {attended_count}
        Total absent: {absent_count}
        Attendance rate: {rate:.2f} percent
        Average feedback score: {
            f"{feedback:.2f}" if pd.notna(feedback) else "Not available"
        }

        Event registration counts: {event_counts.to_dict()}
        Department registration counts: {department_counts.to_dict()}

        Mention important observations.
        Do not invent facts or statistics.
        Return one paragraph only.
        """

        if st.button("Generate HOD Report"):

            with st.spinner("Preparing HOD report..."):

                report, error = generate_ai_text(prompt)

            if error:
                st.error(error)

            elif report:
                st.success("HOD report generated!")

                st.write(report)


# -----------------------------
# PAGE 7: REGISTRATION DATA
# -----------------------------

elif page == "Registration Data":

    st.header("📋 Registration Data")

    if df.empty:

        st.info("No registration records available.")

    else:

        st.dataframe(
            df,
            use_container_width=True
        )

        st.write("Total Registrations:", len(df))

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download CSV",
            data=csv_data,
            file_name="event_registrations.csv",
            mime="text/csv"
        )
