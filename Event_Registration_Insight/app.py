
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# Email function
try:
    from email_sender import send_confirmation_email
except ImportError:
    send_confirmation_email = None


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Event Registration Insight",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Event Registration Insight")


# --------------------------------
# FILE CONFIGURATION
# --------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CSV_FILE = os.path.join(BASE_DIR, "uploaded_dataset.csv")

REQUIRED_COLUMNS = ["Name", "Email", "Event"]


# --------------------------------
# LOAD DATA
# --------------------------------

def load_data():

    if os.path.exists(CSV_FILE):

        try:
            df = pd.read_csv(CSV_FILE)

            for column in REQUIRED_COLUMNS:
                if column not in df.columns:
                    df[column] = ""

            return df

        except Exception:
            return pd.DataFrame(columns=REQUIRED_COLUMNS)

    return pd.DataFrame(columns=REQUIRED_COLUMNS)


df = load_data()

dataset_uploaded = (
    os.path.exists(CSV_FILE)
    and not df.empty
)


# --------------------------------
# SIDEBAR NAVIGATION
# --------------------------------

st.sidebar.title("📊 Event Insight")

if dataset_uploaded:

    page = st.sidebar.radio(
        "Navigation",
        [
            "Upload Dataset",
            "Register",
            "Search & Filter",
            "Charts",
            "AI-Style Insights",
            "Registration Data"
        ]
    )

else:

    page = "Upload Dataset"

    st.sidebar.info(
        "Please upload a CSV dataset to continue."
    )


# --------------------------------
# PAGE 1: UPLOAD DATASET
# --------------------------------

if page == "Upload Dataset":

    st.header("📁 Upload Dataset")

    st.write(
        "Upload your event registration CSV file to get started."
    )

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:

            new_df = pd.read_csv(uploaded_file)

            if new_df.empty:
                st.error("The uploaded CSV file is empty.")

            else:

                missing_columns = [
                    col for col in REQUIRED_COLUMNS
                    if col not in new_df.columns
                ]

                if missing_columns:

                    st.error(
                        "Missing required columns: "
                        + ", ".join(missing_columns)
                    )

                    st.info(
                        "Your CSV must contain: Name, Email, Event"
                    )

                else:

                    st.success("CSV file loaded successfully!")

                    st.subheader("Dataset Preview")

                    st.dataframe(
                        new_df,
                        use_container_width=True
                    )

                    if st.button("Upload and Continue"):

                        # Replace previous dataset
                        new_df.to_csv(
                            CSV_FILE,
                            index=False
                        )

                        st.success(
                            "Dataset uploaded successfully!"
                        )

                        st.rerun()

        except Exception as e:

            st.error(f"Unable to read CSV file: {e}")


# --------------------------------
# PAGE 2: REGISTER
# --------------------------------

elif page == "Register":

    st.header("📝 Event Registration")

    with st.form("registration_form"):

        name = st.text_input("Participant Name")

        email = st.text_input("Email Address")

        event = st.text_input("Event Name")

        submit = st.form_submit_button(
            "Register"
        )

    if submit:

        if not name.strip() or not email.strip() or not event.strip():

            st.warning("Please fill all the fields.")

        elif "@" not in email or "." not in email:

            st.warning("Please enter a valid email address.")

        else:

            current_df = load_data()

            duplicate = current_df[
                (current_df["Email"].astype(str).str.lower() == email.strip().lower())
                & (current_df["Event"].astype(str).str.lower() == event.strip().lower())
            ]

            if not duplicate.empty:

                st.warning(
                    "This participant is already registered for this event."
                )

            else:

                new_registration = pd.DataFrame(
                    [{
                        "Name": name.strip(),
                        "Email": email.strip(),
                        "Event": event.strip()
                    }]
                )

                updated_df = pd.concat(
                    [current_df, new_registration],
                    ignore_index=True
                )

                updated_df.to_csv(
                    CSV_FILE,
                    index=False
                )

                st.success("Registration successful!")

                if send_confirmation_email is not None:

                    try:

                        send_confirmation_email(
                            name.strip(),
                            email.strip(),
                            event.strip()
                        )

                        st.success(
                            "Confirmation email sent successfully!"
                        )

                    except Exception as e:

                        st.warning(
                            f"Registration saved, but email could not be sent: {e}"
                        )

                else:

                    st.info(
                        "Email sender is not available. Registration was saved."
                    )

                st.rerun()


# --------------------------------
# PAGE 3: SEARCH AND FILTER
# --------------------------------

elif page == "Search & Filter":

    st.header("🔍 Search & Filter")

    current_df = load_data()

    search_name = st.text_input(
        "Search by participant name"
    )

    if search_name:

        current_df = current_df[
            current_df["Name"].astype(str).str.contains(
                search_name,
                case=False,
                na=False
            )
        ]

    events = sorted(
        load_data()["Event"].dropna().astype(str).unique().tolist()
    )

    selected_event = st.selectbox(
        "Filter by Event",
        ["All Events"] + events
    )

    if selected_event != "All Events":

        current_df = current_df[
            current_df["Event"].astype(str) == selected_event
        ]

    st.subheader("Search Results")

    st.dataframe(
        current_df,
        use_container_width=True
    )

    st.write("Total Results:", len(current_df))


# --------------------------------
# PAGE 4: CHARTS
# --------------------------------

elif page == "Charts":

    st.header("📈 Event Charts")

    current_df = load_data()

    if current_df.empty:

        st.info("No registration data available.")

    else:

        event_counts = current_df["Event"].value_counts()

        st.subheader("Registrations by Event")

        fig, ax = plt.subplots()

        event_counts.plot(
            kind="bar",
            ax=ax
        )

        ax.set_xlabel("Event")
        ax.set_ylabel("Number of Registrations")
        ax.set_title("Event Registration Count")

        plt.xticks(rotation=45)

        st.pyplot(fig)

        plt.close(fig)

        st.subheader("Event Distribution")

        fig2, ax2 = plt.subplots()

        event_counts.plot(
            kind="pie",
            autopct="%1.1f%%",
            ax=ax2
        )

        ax2.set_ylabel("")

        st.pyplot(fig2)

        plt.close(fig)


# --------------------------------
# PAGE 5: AI-STYLE INSIGHTS
# --------------------------------

elif page == "AI-Style Insights":

    st.header("🤖 AI-Style Insights")

    current_df = load_data()

    if current_df.empty:

        st.info("No data available to generate insights.")

    else:

        total_registrations = len(current_df)

        unique_participants = current_df["Email"].nunique()

        total_events = current_df["Event"].nunique()

        st.subheader("Dataset Insights")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Registrations",
            total_registrations
        )

        col2.metric(
            "Unique Participants",
            unique_participants
        )

        col3.metric(
            "Total Events",
            total_events
        )

        st.divider()

        st.subheader("Automatic Insights")

        event_counts = current_df["Event"].value_counts()

        if not event_counts.empty:

            popular_event = event_counts.idxmax()

            popular_count = event_counts.max()

            st.success(
                f"Most popular event is {popular_event} "
                f"with {popular_count} registrations."
            )

            st.write(
                f"There are {total_events} different events in the dataset."
            )

            st.write(
                f"There are {unique_participants} unique participants."
            )

            st.write(
                f"Average registrations per event: "
                f"{total_registrations / total_events:.2f}"
            )


# --------------------------------
# PAGE 6: REGISTRATION DATA
# --------------------------------

elif page == "Registration Data":

    st.header("📋 Registration Data")

    current_df = load_data()

    st.subheader("All Registration Records")

    st.dataframe(
        current_df,
        use_container_width=True
    )

    st.write(
        "Total Registrations:",
        len(current_df)
    )

    csv_data = current_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download CSV",
        data=csv_data,
        file_name="event_registrations.csv",
        mime="text/csv"
    )
