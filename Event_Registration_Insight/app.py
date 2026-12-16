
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

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #263c63;
}
</style>
""", unsafe_allow_html=True)

# Load CSV data
@st.cache_data
def load_data():
    if os.path.exists("registrations.csv"):
        df = pd.read_csv("registrations.csv")

        required_columns = ["Name", "Email", "Event"]

        for col in required_columns:
            if col not in df.columns:
                df[col] = ""

        df = df[required_columns]
        df = df.fillna("")

        for col in required_columns:
            df[col] = df[col].astype(str).str.strip()

        return df

    return pd.DataFrame(columns=["Name", "Email", "Event"])


# Load data
df = load_data()

# Sidebar
st.sidebar.title("Event Dashboard")

page = st.sidebar.radio(
    "Choose Section",
    [
        "Overview",
        "Search & Filter",
        "Charts",
        "AI-Style Insights",
        "Registration Data"
    ]
)

# Refresh button
if st.sidebar.button("Refresh Data"):
    st.cache_data.clear()
    st.rerun()

# Main heading
st.title("📊 Event Registration Insight")
st.write("Analyze and understand event registration data.")

st.divider()

# Check data
if df.empty:

    st.warning("No registration data found. Please register participants first.")

else:

    # Overview
    if page == "Overview":

        st.subheader("Registration Overview")

        total = len(df)
        unique_participants = df["Email"].nunique()
        total_events = df["Event"].nunique()

        if not df["Event"].empty:
            popular_event = (
                df["Event"].value_counts().idxmax()
                if not df["Event"].value_counts().empty
                else "No events"
            )
        else:
            popular_event = "No events"

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Registrations", total)
        col2.metric("Unique Participants", unique_participants)
        col3.metric("Total Events", total_events)

        st.info(f"Most Popular Event: {popular_event}")

        st.subheader("Recent Registrations")
        st.dataframe(df.tail(5), use_container_width=True)

    # Search and Filter
    elif page == "Search & Filter":

        st.subheader("Search Participants")

        search = st.text_input("Search by Name or Email")

        if search:
            result = df[
                df["Name"].str.contains(search, case=False, na=False)
                |
                df["Email"].str.contains(search, case=False, na=False)
            ]
        else:
            result = df

        events = ["All Events"] + sorted(
            df["Event"].dropna().unique().tolist()
        )

        selected_event = st.selectbox("Filter by Event", events)

        if selected_event != "All Events":
            result = result[result["Event"] == selected_event]

        st.write("Search Results:", len(result))
        st.dataframe(result, use_container_width=True)

    # Charts
    elif page == "Charts":

        st.subheader("Event Registration Charts")

        event_counts = df["Event"].value_counts()

        if event_counts.empty:
            st.warning("No event data available for charts.")

        else:
            col1, col2 = st.columns(2)

            with col1:
                st.write("Event-wise Registrations")

                fig, ax = plt.subplots()
                event_counts.plot(kind="bar", ax=ax)
                ax.set_xlabel("Events")
                ax.set_ylabel("Registrations")
                ax.set_title("Event Registration Count")
                plt.xticks(rotation=30)
                st.pyplot(fig)
                plt.close(fig)

            with col2:
                st.write("Event Popularity")

                fig, ax = plt.subplots()
                ax.pie(
                    event_counts.values,
                    labels=event_counts.index,
                    autopct="%1.1f%%"
                )
                ax.set_title("Event Popularity")
                st.pyplot(fig)
                plt.close(fig)

    # AI-Style Insights
    elif page == "AI-Style Insights":

        st.subheader("Automatic Insights")

        total = len(df)
        event_counts = df["Event"].value_counts()

        st.success(f"Total registrations: {total}")

        if not event_counts.empty:

            popular = event_counts.idxmax()
            count = event_counts.max()

            st.info(
                f"{popular} is the most popular event "
                f"with {count} registrations."
            )

            least = event_counts.idxmin()

            st.info(f"{least} has the lowest number of registrations.")

            st.write("Event-wise Summary")

            for event, count in event_counts.items():
                st.write(f"• {event}: {count} registrations")

        else:
            st.warning("No event information available.")

        st.caption(
            "These are automatic rule-based insights from registration data."
        )

    # Registration Data
    elif page == "Registration Data":

        st.subheader("All Registration Details")

        st.dataframe(df, use_container_width=True)

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Registration CSV",
            data=csv_data,
            file_name="registrations.csv",
            mime="text/csv"
        )

# Footer
st.divider()

st.caption("Event Registration Insight | Python + Streamlit + Pandas")
