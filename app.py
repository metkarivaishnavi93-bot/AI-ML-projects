import streamlit as st
from datetime import datetime
from database import initialize_database, get_connection

initialize_database()

# Page configuration
st.set_page_config(
    page_title="GoalMate AI",
    page_icon="🎯",
    layout="wide"
)

# Dashboard Header
st.title("🎯 GoalMate AI")
st.subheader("Daily Task & Goal Management System")

today = datetime.now().strftime("%A, %d %B %Y")
st.write(f"📅 {today}")

st.divider()

# Welcome Section
st.header("👋 Welcome to your Dashboard")

st.write(
    "Plan your day, achieve your goals, "
    "and improve your productivity."
)

# Dashboard Statistics
st.subheader("📊 Productivity Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📝 Total Tasks", 0)

with col2:
    st.metric("✅ Completed", 0)

with col3:
    st.metric("⏳ Pending", 0)

with col4:
    st.metric("🎯 Active Goals", 0)

st.divider()

# Daily Progress
st.subheader("📈 Daily Progress")

progress = 0

st.progress(progress)
st.write("Completion Rate: 0%")

st.divider()

# AI Recommendation
st.subheader("🤖 AI Recommendations")

st.info(
    "Add your daily tasks to receive "
    "intelligent priority recommendations."
)

st.divider()

# Today's Tasks
st.subheader("📋 Today's Tasks")

st.warning("No tasks added yet.")

# Footer
st.divider()

st.caption("GoalMate AI | Smart Productivity Management System")