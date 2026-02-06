import streamlit as st

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Lumina – Smart Learning Assistant",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# GLOBAL STYLING
# --------------------------------------------------
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}

.card {
    background: rgba(255,255,255,0.08);
    border-radius: 18px;
    padding: 25px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.3);
    height: 100%;
}

.card h3 {
    margin-bottom: 10px;
}

.card p {
    color: #e0e0e0;
}

.stButton button {
    background: linear-gradient(90deg, #7F00FF, #E100FF);
    color: white;
    border-radius: 14px;
    font-weight: bold;
    padding: 0.6em 1.2em;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------
st.markdown("""
<div style="text-align:center; margin-top:50px;">
    <h1 style="font-size:56px;">✨ Lumina</h1>
    <h3>AI-Powered Smart Study Assistant</h3>
    <p style="font-size:18px; margin-top:20px;">
        Upload PDFs • Ask Questions • Listen to Answers • Learn Visually
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# --------------------------------------------------
# FEATURE CARDS
# --------------------------------------------------
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown("""
    <div class="card">
        <h3>📄 Upload PDFs</h3>
        <p>
        Upload up to 5 PDFs.  
        Select any PDF as active.  
        Stored until you remove them.
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/1_Upload_PDF.py", label="Go to Upload")

with col2:
    st.markdown("""
    <div class="card">
        <h3>❓ PDF Q&A</h3>
        <p>
        Ask questions directly from the PDF.  
        Answers are extracted only from content.
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/2_PDF_QA.py", label="Ask Questions")

with col3:
    st.markdown("""
    <div class="card">
        <h3>🔊 Text to Speech</h3>
        <p>
        Convert PDF text into audio.  
        Helps auditory learners & accessibility.
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/3_Text_to_Speech.py", label="Convert to Audio")

with col4:
    st.markdown("""
    <div class="card">
        <h3>🎨 Sketchbook</h3>
        <p>
        Write questions by hand.  
        Convert handwriting to answers from PDF.
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/4_Sketchbook.py", label="Open Sketchbook")

with col5:
    st.markdown("""
    <div class="card">
        <h3>🧠 Quiz</h3>
        <p>
        Test your understanding with MCQs
        generated from the uploaded PDF.
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/5_Quiz.py", label="Take Quiz")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("""
<br><br>
<hr style="border:0.5px solid #444;">
<p style="text-align:center; color:#aaa;">
© 2026 Lumina • Inclusive Learning for All
</p>
""", unsafe_allow_html=True)
