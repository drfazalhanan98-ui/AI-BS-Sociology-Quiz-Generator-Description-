
import streamlit as st

# Application configuration
st.set_page_config(
    page_title="AI BS Sociology Quiz Generator",
    page_icon="📚",
    layout="wide"
)

# Application title
st.title("📚 AI BS Sociology Quiz Generator")

# Introduction
st.write(
    "An AI-powered application for generating "
    "academic quizzes for BS Sociology students."
)

# Sidebar
st.sidebar.title("Quiz Settings")

semester = st.sidebar.selectbox(
    "Select Semester",
    [
        "1st Semester",
        "2nd Semester",
        "3rd Semester",
        "4th Semester",
        "5th Semester",
        "6th Semester",
        "7th Semester",
        "8th Semester"
    ]
)

# Main section
st.header("Quiz Generator")

st.write("Selected Semester:", semester)

topic = st.text_input(
    "Enter Sociology Topic",
    placeholder="Example: Social Stratification"
)

if st.button("Generate Quiz"):
    if topic:
        st.success(f"Your quiz topic is: {topic}")
        st.info("AI question generation will be added in the next development stage.")
    else:
        st.warning("Please enter a Sociology topic.")
