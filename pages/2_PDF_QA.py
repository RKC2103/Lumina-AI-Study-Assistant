import streamlit as st
from pypdf import PdfReader
from io import BytesIO
from gtts import gTTS
import tempfile

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Lumina – PDF Q&A",
    page_icon="❓",
    layout="wide"
)

# --------------------------------------------------
# DARK THEME (MATCHES app.py)
# --------------------------------------------------
st.markdown("""
<style>

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.stApp {
    background: radial-gradient(circle at top, #0f172a, #020617);
    color: #e5e7eb;
}

.card {
    background: linear-gradient(180deg, #111827, #0b1220);
    padding: 28px;
    border-radius: 20px;
    box-shadow: 0 16px 40px rgba(0,0,0,0.5);
    margin-bottom: 24px;
}

h1, h2, h3 {
    color: white;
}

p {
    color: #9ca3af;
}

.stTextInput input {
    background: #020617;
    color: white;
    border-radius: 14px;
    border: 1px solid #1e293b;
}

.stButton button {
    background: linear-gradient(90deg, #3b82f6, #06b6d4);
    color: white;
    border-radius: 14px;
    padding: 0.6em 1.4em;
    font-weight: 600;
    border: none;
}

.stButton button:hover {
    transform: scale(1.05);
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# CHECK ACTIVE PDF
# --------------------------------------------------
if (
    "uploaded_pdfs" not in st.session_state
    or "active_pdf" not in st.session_state
    or st.session_state.active_pdf is None
):
    st.warning("Please upload and select a PDF first.")
    st.stop()

pdf_name = st.session_state.active_pdf
pdf_bytes = st.session_state.uploaded_pdfs[pdf_name]

# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.title("❓ PDF Question & Answer")
st.success(f"Active PDF: {pdf_name}")
st.markdown("</div>", unsafe_allow_html=True)

# --------------------------------------------------
# EXTRACT PDF TEXT (LINE BY LINE)
# --------------------------------------------------
@st.cache_data(show_spinner=False)
def extract_text_lines(pdf_bytes):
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

pdf_lines = extract_text_lines(pdf_bytes)

# --------------------------------------------------
# STRICT ANSWER FINDER (DJANGO-STYLE)
# --------------------------------------------------
def find_answer(question, lines):
    # remove very short junk words
    q_words = [w for w in question.lower().split() if len(w) > 3]

    best_score = 0
    best_index = -1

    for i, line in enumerate(lines):
        line_lower = line.lower()
        matches = sum(word in line_lower for word in q_words)

        # STRICT THRESHOLD
        if matches > best_score and matches >= max(2, len(q_words) // 2):
            best_score = matches
            best_index = i

    # ❌ Reject if not enough match
    if best_index == -1:
        return None

    # ✅ Collect heading + explanation
    answer_block = [lines[best_index]]

    for j in range(best_index + 1, min(best_index + 6, len(lines))):
        if len(lines[j]) < 25:
            break
        answer_block.append(lines[j])

    return " ".join(answer_block)

# --------------------------------------------------
# QUESTION UI
# --------------------------------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

question = st.text_input("Ask a question from this PDF")

if question:
    answer = find_answer(question, pdf_lines)

    if answer:
        st.subheader("📘 Answer")
        st.write(answer)

        if st.button("🔊 Listen to Answer"):
            tts = gTTS(answer)
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
                tts.save(f.name)
                st.audio(f.name)
    else:
        st.warning("⚠️ This information is not available in the uploaded PDF.")

st.markdown("</div>", unsafe_allow_html=True)
