import streamlit as st
from pypdf import PdfReader
from io import BytesIO
from gtts import gTTS
import tempfile

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Lumina – Text to Speech",
    page_icon="🔊",
    layout="wide"
)

# --------------------------------------------------
# DARK THEME (MATCHES app.py)
# --------------------------------------------------
st.markdown("""
<style>

/* Hide Streamlit UI */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Background */
.stApp {
    background: radial-gradient(circle at top, #0f172a, #020617);
    color: #e5e7eb;
}

/* Card */
.card {
    background: linear-gradient(180deg, #111827, #0b1220);
    padding: 28px;
    border-radius: 20px;
    box-shadow: 0 16px 40px rgba(0,0,0,0.5);
    margin-bottom: 24px;
}

/* Headings */
h1, h2, h3 {
    color: white;
}

/* Text */
p {
    color: #9ca3af;
}

/* Button */
.stButton button {
    background: linear-gradient(90deg, #3b82f6, #06b6d4);
    color: white;
    border-radius: 14px;
    padding: 0.7em 1.6em;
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
st.title("🔊 Text to Speech")
st.success(f"Active PDF: {pdf_name}")
st.markdown("""
<p>
Convert your study material into audio.  
Ideal for revision, multitasking, and accessibility for visually impaired learners.
</p>
""", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# --------------------------------------------------
# EXTRACT FULL TEXT
# --------------------------------------------------
@st.cache_data(show_spinner=False)
def extract_text(pdf_bytes):
    reader = PdfReader(BytesIO(pdf_bytes))
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text() + "\n"
    return text

pdf_text = extract_text(pdf_bytes)

# --------------------------------------------------
# AUDIO CONVERSION
# --------------------------------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

if st.button("🎧 Convert Entire PDF to Audio"):
    with st.spinner("Converting PDF to audio..."):
        tts = gTTS(pdf_text[:4000])  # safe length
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            tts.save(f.name)

            st.success("Audio ready!")
            st.audio(f.name)

st.markdown("</div>", unsafe_allow_html=True)
