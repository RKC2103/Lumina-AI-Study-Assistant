import streamlit as st

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Upload PDFs – Lumina",
    page_icon="📄",
    layout="centered"
)

# --------------------------------------------------
# DARK BLUE THEME (MATCHES app.py)
# --------------------------------------------------
st.markdown("""
<style>

/* Remove Streamlit chrome */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Background */
.stApp {
    background: radial-gradient(circle at top, #0f172a, #020617);
    color: #e5e7eb;
}

/* Cards */
.card {
    background: linear-gradient(180deg, #111827, #0b1220);
    padding: 26px;
    border-radius: 20px;
    box-shadow: 0 14px 40px rgba(0,0,0,0.45);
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

/* File uploader */
[data-testid="stFileUploader"] {
    background: #020617;
    border-radius: 14px;
    padding: 14px;
}

/* Radio */
.stRadio > div {
    background: #020617;
    padding: 16px;
    border-radius: 14px;
}

/* Buttons */
.stButton button {
    background: linear-gradient(90deg, #3b82f6, #06b6d4);
    color: white;
    border-radius: 14px;
    padding: 0.6em 1.2em;
    font-weight: 600;
    border: none;
}

.stButton button:hover {
    transform: scale(1.05);
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.title("📄 Upload PDFs")
st.write(
    "Upload up to **5 PDFs**. The selected PDF becomes active "
    "for Q&A, Text-to-Speech, Sketchbook, and Quiz."
)
st.markdown("</div>", unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "uploaded_pdfs" not in st.session_state:
    st.session_state.uploaded_pdfs = {}

if "active_pdf" not in st.session_state:
    st.session_state.active_pdf = None

# --------------------------------------------------
# UPLOAD SECTION
# --------------------------------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

uploaded_files = st.file_uploader(
    "Choose PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    if len(uploaded_files) > 5:
        st.error("You can upload a maximum of 5 PDFs only.")
    else:
        for file in uploaded_files:
            if file.name not in st.session_state.uploaded_pdfs:
                st.session_state.uploaded_pdfs[file.name] = file.read()
                st.session_state.active_pdf = file.name

        st.success("PDFs uploaded successfully!")

st.markdown("</div>", unsafe_allow_html=True)

# --------------------------------------------------
# ACTIVE PDF SELECTION
# --------------------------------------------------
if st.session_state.uploaded_pdfs:
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("📚 Uploaded PDFs")

    selected_pdf = st.radio(
        "Select active PDF:",
        list(st.session_state.uploaded_pdfs.keys()),
        index=list(st.session_state.uploaded_pdfs.keys()).index(
            st.session_state.active_pdf
        )
    )

    st.session_state.active_pdf = selected_pdf
    st.success(f"Active PDF: {selected_pdf}")

    st.markdown("</div>", unsafe_allow_html=True)
