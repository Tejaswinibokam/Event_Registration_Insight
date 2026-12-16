
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# Page configuration
st.set_page_config(
    page_title="Event Registration Insight",
    page_icon="📊",
    layout="wide"
)

# CSV file path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "registrations.csv")

COLUMNS = ["Name", "Email", "Event"]


# Load CSV data
@st.cache_data
def load_data():
    if os.path.exists(CSV_FILE):
        try:
            df = pd.read_csv(CSV_FILE)

            for col in COLUMNS:
                if col not in df.columns:
                    df[col] = ""

            return df[COLUMNS].fillna("")

        except Exception as e:
            st.error(f"CSV loading error: {e}")

    return pd.DataFrame(columns=COLUMNS)


# Save registration
def save_registration(name, email, event):
    df = load_data()

    # Check duplicate registration
    duplicate = df[
        (df["Email"].str.strip().str.lower() == email.lower()) &
        (df["Event"].str.strip().str.lower() == event.lower())
    ]

    if not duplicate.empty:
        return False, "You have already registered for this event."

    new_data = pd.DataFrame(
        [[name, email, event]],
        columns=COLUMNS
    )

    # Append data to CSV
    if os.path.exists(CSV_FILE):
        new_data.to_csv(
            CSV_FILE,
            mode="a",
            header=False,
            index=False
        )
    else:
        new_data.to_csv(CSV_FILE, index=False)

    load_data.clear()

    return True, "Registration successful!"


# Load data
df = load_data()

# Title
st.title("📊 Event Registration Insight")
st.write("Analyze and manage event registration data.")

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Register",
        "Overview",
        "Search & Filter",
        "Charts",
        "AI-Style Insights",
        "Registration Data"
    ]
)

# Refresh button
if st.sidebar.button("🔄 Refresh Data"):
    st.cache_data.clear()
    st.rerun()


# REGISTER PAGE
if page == "Register":

    st.subheader("📝 Online Event Registration")

    with st.form("registration_form"):

        name = st.text_input("Full Name")
        email = st.text_input("Email Address")

        event = st.selectbox(
            "Select Event",
            [
                "Python Workshop",
                "AI Seminar",
                "Web Development",
                "Data Science Workshop",
                "Technical Fest"
            ]
        )

        submitted = st.form_submit_button("Register Now")

        if submitted:

            if not name.strip() or not email.strip():
                st.error("Please enter your name and email.")

            elif "@" not in email or "." not in email:
                st.error("Please enter a valid email address.")

            else:
                success, message = save_registration(
                    name.strip(),
                    email.strip(),
                    event
                )

                if success:
                    st.success(message)
                    st.balloons()
                    st.rerun()
                else:
                    st.warning(message)


# OVERVIEW PAGE
elif page == "Overview":

    st.subheader("Registration Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Registrations", len(df))

    with col2:
        st.metric("Total Events", df["Event"].nunique())

    with col3:
        st.metric("Total Participants", df["Name"].nunique())

    st.subheader("Recent Registrations")
    st.dataframe(df.tail(5), use_container_width=True)

    if not df.empty:
        popular = df["Event"].value_counts().idxmax()
        st.success(f"Most Popular Event: {popular}")
    else:
        st.info("No registrations available yet.")


# SEARCH AND FILTER PAGE
elif page == "Search & Filter":

    st.subheader("Search Participants")

    search = st.text_input("Search by Name or Email")

    events = ["All"] + sorted(
        df["Event"].dropna().unique().tolist()
    )

    selected_event = st.selectbox("Filter by Event", events)

    filtered = df.copy()

    if search:
        filtered = filtered[
            filtered["Name"].str.contains(
                search, case=False, na=False
            )
            |
            filtered["Email"].str.contains(
                search, case=False, na=False
            )
        ]

    if selected_event != "All":
        filtered = filtered[
            filtered["Event"] == selected_event
        ]

    st.dataframe(filtered, use_container_width=True)
    st.write(f"Found {len(filtered)} registrations.")


# CHARTS PAGE
elif page == "Charts":

    st.subheader("Event Analytics")

    event_counts = df["Event"].value_counts()

    if not event_counts.empty:

        col1, col2 = st.columns(2)

        with col1:
            st.write("Event-wise Registrations")
            st.bar_chart(event_counts)

        with col2:
            st.write("Event Distribution")

            fig, ax = plt.subplots()

            event_counts.plot(
                kind="pie",
                autopct="%1.1f%%",
                ax=ax
            )

            ax.set_ylabel("")
            st.pyplot(fig)
            plt.close(fig)

    else:
        st.info("No event data available.")


# AI-STYLE INSIGHTS PAGE
elif page == "AI-Style Insights":

    st.subheader("🤖 Automatic Insights")

    total = len(df)
    st.write(f"Total registrations: {total}")

    event_counts = df["Event"].value_counts()

    if not event_counts.empty:

        popular = event_counts.idxmax()
        count = event_counts.max()

        st.success(
            f"{popular} is the most popular event "
            f"with {count} registrations."
        )

        st.write("Event-wise Analysis")

        for event_name, number in event_counts.items():
            st.write(
                f"• {event_name}: {number} registrations"
            )

    else:
        st.info("No event details available.")

    st.write(f"Unique participants: {df['Name'].nunique()}")

    st.caption(
        "Insights are generated using Python data analysis rules."
    )


# REGISTRATION DATA PAGE
elif page == "Registration Data":

    st.subheader("All Registration Records")

    st.dataframe(df, use_container_width=True)

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Registration CSV",
        data=csv_data,
        file_name="registrations.csv",
        mime="text/csv"
    )


# Footer
st.markdown("---")
st.caption(
    "Event Registration Insight | Python + Streamlit + Pandas"
)
