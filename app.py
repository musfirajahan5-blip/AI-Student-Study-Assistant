import streamlit as st
import random

st.title("📚 Free AI Student Study Assistant")
st.write("Ask questions, get explanations, quizzes, and summaries!")

# -----------------------------
# 1. KNOWLEDGE BASE (mini AI brain)
# -----------------------------
knowledge = {
    "machine learning": "Machine Learning is a branch of AI where computers learn patterns from data to make predictions.",
    "python": "Python is a simple programming language used in AI, ML, data science, and web development.",
    "ai": "Artificial Intelligence is the simulation of human intelligence in machines.",
    "data science": "Data Science is the field of extracting insights from data using statistics and ML.",
    "deep learning": "Deep Learning is a part of ML that uses neural networks inspired by the human brain."
}

# -----------------------------
# 2. FUNCTIONS
# -----------------------------
def get_answer(question):
    question = question.lower()

    for key in knowledge:
        if key in question:
            return knowledge[key]

    return "Sorry, I don't know that yet. Try asking about ML, Python, AI, or Data Science."


def generate_quiz(topic):
    topic = topic.lower()

    quizzes = {
        "python": [
            "What is Python used for?",
            "Is Python a compiled or interpreted language?",
            "Name one application of Python."
        ],
        "machine learning": [
            "What is Machine Learning?",
            "Give one example of ML in real life.",
            "Is ML part of AI?"
        ],
        "ai": [
            "What does AI stand for?",
            "Where is AI used in daily life?",
            "Can machines think like humans?"
        ]
    }

    return quizzes.get(topic, ["No quiz available for this topic yet."])


def summarize(text):
    sentences = text.split(".")
    return sentences[0] if len(sentences) > 0 else text


# -----------------------------
# 3. UI
# -----------------------------
option = st.radio(
    "Choose feature:",
    ["Ask Question", "Generate Quiz", "Summarize Notes"]
)

# -----------------------------
# 4. FEATURE 1 - Q&A
# -----------------------------
if option == "Ask Question":
    user_input = st.text_input("Ask your question")

    if user_input:
        st.success(get_answer(user_input))

# -----------------------------
# 5. FEATURE 2 - QUIZ
# -----------------------------
elif option == "Generate Quiz":
    topic = st.text_input("Enter topic (python / ai / machine learning)")

    if topic:
        questions = generate_quiz(topic)
        for i, q in enumerate(questions, 1):
            st.write(f"{i}. {q}")

# -----------------------------
# 6. FEATURE 3 - SUMMARY
# -----------------------------
elif option == "Summarize Notes":
    text = st.text_area("Paste your notes here")

    if text:
        st.success("Summary:")
        st.write(summarize(text))