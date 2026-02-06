import streamlit as st
from streamlit_drawable_canvas import st_canvas
from PIL import Image
import pytesseract
from pypdf import PdfReader
from io import BytesIO
from gtts import gTTS
import tempfile

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Lumina – Sketchbook",
    page_icon="🎨",
    layout="wide"
)

# --------------------------------------------------
# DARK LUMINA THEME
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
    padding: 26px;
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

/* Buttons */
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

/* Sliders / Inputs */
.stSlider > div {
    color: white;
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
st.title("🎨 Sketchbook")
st.success(f"Active PDF: {pdf_name}")
st.markdown("""
<p>
Write your questions naturally using handwriting.  
Lumina recognizes your text and finds answers directly from the uploaded PDF.
</p>
""", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# --------------------------------------------------
# EXTRACT PDF TEXT
# --------------------------------------------------
@st.cache_data(show_spinner=False)
def extract_pdf_text(pdf_bytes):
    reader = PdfReader(BytesIO(pdf_bytes))
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text() + "\n"
    return text

pdf_text = extract_pdf_text(pdf_bytes)

# --------------------------------------------------
# DRAWING CONTROLS
# --------------------------------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.subheader("🖌 Drawing Controls")

col1, col2, col3 = st.columns(3)

with col1:
    drawing_mode = st.selectbox(
        "Tool",
        ("freedraw", "line", "rect", "circle", "eraser")
    )

with col2:
    stroke_width = st.slider("Brush Size", 1, 25, 3)

with col3:
    stroke_color = st.color_picker("Color", "#ffffff")

st.markdown("</div>", unsafe_allow_html=True)

# --------------------------------------------------
# CANVAS
# --------------------------------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.subheader("✍️ Write your question")

canvas = st_canvas(
    fill_color="rgba(255,255,255,1)",
    stroke_width=stroke_width,
    stroke_color=stroke_color,
    background_color="white",
    height=400,
    width=900,
    drawing_mode=drawing_mode,
    key="canvas",
)

st.markdown("</div>", unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "sketch_text" not in st.session_state:
    st.session_state.sketch_text = ""

if "sketch_answer" not in st.session_state:
    st.session_state.sketch_answer = ""

# --------------------------------------------------
# ANSWER FINDER
# --------------------------------------------------
def find_answer(question, text):
    paras = text.split("\n")
    q_words = question.lower().split()
    best_para = ""
    best_score = 0

    for p in paras:
        score = sum(word in p.lower() for word in q_words)
        if score > best_score and len(p) > 50:
            best_score = score
            best_para = p.strip()

    return best_para if best_score > 0 else None

# --------------------------------------------------
# OCR + ANSWER
# --------------------------------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

if st.button("🧠 Convert Handwriting to Answer"):
    if canvas.image_data is not None:
        image = Image.fromarray(canvas.image_data.astype("uint8"))
        gray = image.convert("L")

        recognized_text = pytesseract.image_to_string(gray).strip()
        st.session_state.sketch_text = recognized_text

        answer = find_answer(recognized_text, pdf_text)
        st.session_state.sketch_answer = answer if answer else ""

st.markdown("</div>", unsafe_allow_html=True)

# --------------------------------------------------
# OUTPUT
# --------------------------------------------------
if st.session_state.sketch_text:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📝 Recognized Text")
    st.write(st.session_state.sketch_text)
    st.markdown("</div>", unsafe_allow_html=True)

if st.session_state.sketch_answer:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📘 Answer from PDF")
    clean_answer = st.session_state.sketch_answer[:500]
    st.write(clean_answer)

    if st.button("🔊 Listen to Answer"):
        tts = gTTS(clean_answer)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            tts.save(f.name)
            st.audio(f.name)

    st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state.sketch_text:
    st.warning("No relevant answer found in the PDF.")
