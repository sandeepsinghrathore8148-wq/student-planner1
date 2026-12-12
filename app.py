"""
Smart Student Planner
---------------------
A beginner-friendly Streamlit app that helps you split your study time
across subjects before exams.

Run it with:
    streamlit run app.py
"""

import pandas as pd
import streamlit as st

# ---------- Page setup ----------
st.set_page_config(page_title="Smart Student Planner", page_icon="📚", layout="centered")

st.title("📚 Smart Student Planner")
st.write("Tell me about your exam situation and I'll work out how much time you can give each subject.")

# ---------- Step 1: Inputs (sliders) ----------
st.header("1. Your details")

num_subjects = st.slider("Number of subjects", min_value=1, max_value=10, value=4)
daily_hours = st.slider("Daily study hours", min_value=0.5, max_value=12.0, value=4.0, step=0.5)
days_left = st.slider("Days until exams", min_value=1, max_value=120, value=30)

# ---------- Step 2: Simple maths ----------
total_hours = daily_hours * days_left          # all the study time you have
hours_per_subject = total_hours / num_subjects  # an equal split

# ---------- Step 3: Metrics ----------
st.header("2. Your study budget")

col1, col2, col3 = st.columns(3)
col1.metric("Total study hours", f"{total_hours:.1f} h")
col2.metric("Hours per subject", f"{hours_per_subject:.1f} h")
col3.metric("Daily hours per subject", f"{daily_hours / num_subjects:.1f} h")

# A friendly nudge if the plan looks very tight
if daily_hours / num_subjects < 0.5:
    st.warning("That's under 30 minutes a day per subject. Consider adding study hours or focusing on fewer subjects at a time.")
else:
    st.success("Nice! You have a workable amount of time for each subject.")

# ---------- Step 4: Optional customisation ----------
st.header("3. Customise (optional)")
st.write("Name your subjects and rate how difficult each one is. Harder subjects get more hours.")

names = []
difficulty = []

with st.expander("Name subjects and set difficulty", expanded=False):
    for i in range(num_subjects):
        left, right = st.columns([1, 2])
        name = left.text_input(f"Subject {i + 1}", value=f"Subject {i + 1}", key=f"name_{i}")
        level = right.slider(f"Difficulty of {name}", min_value=1, max_value=5, value=3, key=f"level_{i}")
        names.append(name)
        difficulty.append(level)

# If the expander was never opened, the loop above still runs, so lists are always filled.
total_difficulty = sum(difficulty)
subject_hours = [total_hours * level / total_difficulty for level in difficulty]

# ---------- Step 5: Results ----------
st.header("4. Your plan")

plan = pd.DataFrame(
    {
        "Subject": names,
        "Difficulty (1-5)": difficulty,
        "Total hours": [round(h, 1) for h in subject_hours],
        "Hours per day": [round(h / days_left, 2) for h in subject_hours],
    }
)

st.dataframe(plan, hide_index=True, use_container_width=True)
st.bar_chart(plan.set_index("Subject")["Total hours"])

st.caption("Tip: if every subject has the same difficulty, your hours are split equally.")