# psmain.py
import os
import streamlit as st
from decouple import config
from crewai import Crew
from psagent import CustomAgents
from pstasks import CustomTasks

# Load Cohere API key
COHERE_API_KEY = config("COHERE_API_KEY", default=None)
if not COHERE_API_KEY:
    st.error("⚠️ COHERE_API_KEY not found. Please set it in your .env file.")
    st.stop()
os.environ["COHERE_API_KEY"] = COHERE_API_KEY

# Page config — wide layout
st.set_page_config(
    page_title="Personal Finance & Savings Advisor (INR)",
    page_icon="💰",
    layout="wide"
)

# Override Streamlit container width for full screen
st.markdown(
    """
    <style>
    /* Remove max-width limitation */
    .block-container {
        padding: 2rem;
        max-width: 100% !important;
    }

    /* Make text area full width */
    textarea, input, .stButton>button {
        width: 100% !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# App Title
st.title("💰 Personal Finance & Savings Advisor (INR)")
st.markdown(
    "Easily analyze your monthly expenses in **₹ Indian Rupees** "
    "and get a customized savings & investment plan."
)

# Input Section
st.subheader("📥 Input Details")
month = st.text_input("Month of analysis", "August 2025")

expenses_text = st.text_area(
    "Enter your expenses (₹ Indian Rupees)",
    height=300,
    placeholder=(
        "Example:\n"
        "Salary: +₹120000\n"
        "Rent: ₹25000\n"
        "Groceries: ₹8200\n"
        "Dining Out: ₹3500\n"
        "Transport: ₹1800\n"
        "Fuel: ₹3200\n"
        "Electricity Bill: ₹2400\n"
        "Internet: ₹900\n"
        "Netflix Subscription: ₹649\n"
        "Gym Membership: ₹1500\n"
        "Shopping: ₹4200\n"
        "Insurance Premium: ₹3000\n"
        "Miscellaneous: ₹1600"
    )
)

analyze_btn = st.button("🔍 Analyze & Plan", use_container_width=True)

# Output Section
st.subheader("📊 Output")
output_box = st.empty()

# Run CrewAI
if analyze_btn:
    if not expenses_text.strip():
        st.warning("⚠️ Please enter your expenses before analyzing.")
    else:
        with st.spinner("Analyzing your expenses and preparing your financial plan..."):
            agents = CustomAgents(COHERE_API_KEY)
            tasks = CustomTasks()

            expense_agent = agents.expense_analyzer()
            savings_agent = agents.savings_investment_planner()

            task1 = tasks.analyze_expenses(expense_agent, expenses_text, month)
            task2 = tasks.create_savings_plan(savings_agent)

            crew = Crew(
                agents=[expense_agent, savings_agent],
                tasks=[task1, task2],
                verbose=True
            )
            result = crew.kickoff()

        output_box.markdown(f"**Your Personalized Plan for {month}**\n\n{result}")
