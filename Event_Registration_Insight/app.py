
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

# Load CSV data
@st.cache_data
def load_data():
    if os.path.exists(CSV_FILE):
        try:
            df = pd.read_csv(CSV_FILE)

            required_columns = ["Name", "Email", "Event"]

            for col in required_columns:
                if col not in df.columns:
                    df[col] = ""

            df = df[required_columns]
            df = df.fillna("")

            return df

        except Exception as e:
            st.error(f"CSV loading error: {e}")

    return pd.DataFrame(columns=["Name", "Email", "Event"])


# Load data
df = load_data()

# Title
st.title("📊 Event Registration Insight")
st.write("Analyze and understand event registration data.")

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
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

# Check data
if df.empty:
    st.warning("No registration data found. Please register participants first.")
    st.info(f"Expected CSV file location: {CSV_FILE}")

else:

    # Overview
    if page == "Overview":

        st.subheader("Registration Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Registrations", len(df))

        with col2:
            st.metric(
                "Total Events",
                df["Event"].nunique()
            )

        with col3:
            st.metric(
                "Total Participants",
                df["Name"].nunique()
            )

        st.subheader("Recent Registrations")
        st.dataframe(df.tail(5), use_container_width=True)

        if not df["Event"].dropna().empty:
            popular = df["Event"].value_counts().idxmax()
            st.success(f"Most Popular Event: {popular}")

    # Search and Filter
    elif page == "Search & Filter":

        st.subheader("Search Participants")

        search = st.text_input("Search by Name or Email")

        events = ["All"] + sorted(
            df["Event"].dropna().unique().tolist()
        )

        selected_event = st.selectbox(
            "Filter by Event",
            events
        )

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

        st.write("Search Results")
        st.dataframe(filtered, use_container_width=True)

        st.write(f"Found {len(filtered)} registrations.")

    # Charts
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
            st.info("No event information available.")

    # AI Style Insights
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

            for event, number in event_counts.items():
                st.write(
                    f"• {event}: {number} registrations"
                )

        else:
            st.info("Event details are not available.")

        if not df["Name"].empty:
            st.write(
                f"Unique participants: {df['Name'].nunique()}"
            )

        st.caption(
            "These insights are generated using Python data analysis rules."
        )

    # Registration Data
    elif page == "Registration Data":

        st.subheader("All Registration Records")

        st.dataframe(
            df,
            use_container_width=True
        )

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Registration CSV",
            data=csv_data,
            file_name="registrations.csv",
            mime="text/csv"
        )

# Footer
st.markdown("---")
st.caption("Event Registration Insight | Python + Streamlit + Pandas")
