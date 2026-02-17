import streamlit as st
from questions import QUESTION_BANK

# -------------------------
# Function to generate questions
# -------------------------
def generate_questions(found_skills):
    questions = []

    for skill in found_skills:
        if skill in QUESTION_BANK:
            questions.extend(QUESTION_BANK[skill])

    return questions


# -------------------------
# Streamlit UI Starts Here
# -------------------------

st.title("🎯 AI Interview Platform")

st.write("Enter your skills (comma separated) to generate interview questions.")

skills_input = st.text_input("Enter Skills")

if st.button("Generate Questions"):

    if skills_input.strip() == "":
        st.warning("Please enter at least one skill.")
    else:
        found_skills = [skill.strip() for skill in skills_input.split(",")]

        questions = generate_questions(found_skills)

        if questions:
            st.success("Interview Questions Generated")
            for q in questions:
                st.write("•", q)
        else:
            st.error("No questions found for these skills.")
