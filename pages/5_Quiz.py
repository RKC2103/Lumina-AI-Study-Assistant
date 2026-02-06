import streamlit as st
from pypdf import PdfReader
from io import BytesIO
import random

st.set_page_config(
    page_title="Lumina – Quiz",
    page_icon="🧠",
    layout="wide",
)

st.title("🧠 Quiz from PDF")

# -------------------------------
# CHECK ACTIVE PDF
# -------------------------------
if (
    "active_pdf" not in st.session_state
    or st.session_state.active_pdf is None
    or "uploaded_pdfs" not in st.session_state
):
    st.warning("Please upload and select a PDF first.")
    st.stop()

pdf_name = st.session_state.active_pdf
pdf_bytes = st.session_state.uploaded_pdfs[pdf_name]

st.success(f"Quiz based on: {pdf_name}")

# -------------------------------
# EXTRACT TEXT
# -------------------------------
def extract_lines(pdf_bytes):
    reader = PdfReader(BytesIO(pdf_bytes))
    lines = []
    for page in reader.pages:
        text = page.extract_text()
        if text:
            for line in text.split("\n"):
                clean = line.strip()
                if clean:
                    lines.append(clean)
    return lines

lines = extract_lines(pdf_bytes)

# -------------------------------
# BUILD QUESTIONS (ONCE)
# -------------------------------
if "quiz_questions" not in st.session_state:
    topics = []
    explanations = []

    for i in range(len(lines) - 1):
        if len(lines[i]) < 60:  # heading-like
            topics.append(lines[i])
            explanations.append(lines[i + 1])

    questions = []
    for i in range(min(10, len(topics))):
        correct = explanations[i]
        wrong = random.sample(
            [e for e in explanations if e != correct],
            min(3, len(explanations) - 1),
        )

        options = wrong + [correct]
        random.shuffle(options)

        questions.append({
            "q": f"What is {topics[i]}?",
            "options": options,
            "answer": correct
        })

    st.session_state.quiz_questions = questions
    st.session_state.user_answers = {}

questions = st.session_state.quiz_questions

# -------------------------------
# QUIZ UI
# -------------------------------
for idx, q in enumerate(questions):
    st.subheader(f"Q{idx + 1}. {q['q']}")

    selected = st.radio(
        "Choose one:",
        q["options"],
        key=f"quiz_q_{idx}",   # ✅ UNIQUE KEY
        index=None
    )

    st.session_state.user_answers[idx] = selected

# -------------------------------
# SUBMIT & SCORE
# -------------------------------
if st.button("✅ Submit Quiz"):
    score = 0
    for idx, q in enumerate(questions):
        if st.session_state.user_answers.get(idx) == q["answer"]:
            score += 1

    st.success(f"🎉 Your Score: {score} / {len(questions)}")

    if score >= 7:
        st.balloons()
