import streamlit as st
import requests

# 🌐 Page config & CSS
st.set_page_config(page_title="AI Exam Assistant", page_icon="📚", layout="wide")

st.markdown("""
<style>
/* Modern styling */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

html, body, [class*="css"]  {
    font-family: 'Inter', sans-serif;
}

/* Gradient Title */
.title-container {
    text-align: center;
    padding: 2rem 0;
    animation: fadeInDown 1s ease-in-out;
}

.title { 
    background: linear-gradient(90deg, #00f5d4, #0077b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 4rem; 
    font-weight: 800; 
    margin-bottom: 0.5rem; 
}

.subtitle {
    color: #a0aab2;
    font-size: 1.2rem;
    font-weight: 400;
}

/* Glassmorphism Cards */
.card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border-radius: 15px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    padding: 25px;
    margin: 15px 0;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.15);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.3);
}

.card h4 {
    color: #00f5d4;
    margin-top: 0;
    margin-bottom: 20px;
    font-weight: 600;
    font-size: 1.5rem;
}

.answer-box {
    color: #e0e0e0;
    line-height: 1.7;
    font-size: 1.05rem;
}

/* Animations */
@keyframes fadeInDown {
    0% {
        opacity: 0;
        transform: translateY(-20px);
    }
    100% {
        opacity: 1;
        transform: translateY(0);
    }
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="title-container">
    <div class="title">📚 AI Exam Assistant</div>
    <div class="subtitle">Your intelligent companion for studying and exam preparation</div>
</div>
""", unsafe_allow_html=True)

# 🔹 Session State Initialization
if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []

# 🔹 Tabs
st.markdown("<br>", unsafe_allow_html=True)
tab1, tab2, tab3 = st.tabs(["📄 Upload Document", "❓ Ask Questions", "🧠 Generate Content"])

# 📄 Upload Tab
with tab1:
    st.markdown("### 📄 Upload your Study Material")
    st.write("Upload a PDF file to begin your interactive learning session.")
    uploaded_file = st.file_uploader("Choose a PDF document", type=["pdf"], label_visibility="collapsed")

    if uploaded_file:
        if st.button("🚀 Upload & Process", use_container_width=True, type="primary"):
            with st.spinner("Uploading and analyzing your document... This might take a moment."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
                    res = requests.post("http://127.0.0.1:8000/upload", files=files)
                    
                    if res.status_code == 200:
                        st.success(f"✅ File `{uploaded_file.name}` uploaded and processed successfully!")
                        if uploaded_file.name not in st.session_state.uploaded_files:
                            st.session_state.uploaded_files.append(uploaded_file.name)
                    else:
                        st.error(f"Failed to upload. Server returned status {res.status_code}.")
                except Exception as e:
                    st.error(f"Error connecting to backend: {e}")

# ❓ Ask Tab
with tab2:
    st.markdown("### ❓ Ask Questions")
    st.write("Ask any questions related to your uploaded documents, and our AI will provide detailed answers.")
    
    if st.session_state.uploaded_files:
        col1, col2 = st.columns([1, 2])
        with col1:
            pdf_choice_ask = st.selectbox("Select Document", st.session_state.uploaded_files, key="ask_pdf")
        with col2:
            question = st.text_input("Type your question here...")

        if st.button("🔍 Get Answer", type="primary"):
            if question.strip() == "":
                st.warning("Please type a question first!")
            else:
                with st.spinner("Analyzing document and thinking..."):
                    try:
                        res = requests.post(
                            "http://127.0.0.1:8000/ask",
                            params={"file_name": pdf_choice_ask, "question": question}
                        )
                        if res.status_code == 200:
                            answer = res.json().get("answer", "")
                            
                            # Safely replace newline with break tags for HTML
                            formatted_answer = str(answer).replace("\\n", "<br>").replace("\n", "<br>")
                            
                            st.markdown(f"""
                            <div class="card">
                                <h4>🧠 AI Response</h4>
                                <div class="answer-box">{formatted_answer}</div>
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.error(f"Failed to get answer. Status code: {res.status_code}")
                    except Exception as e:
                        st.error(f"Error connecting to backend: {e}")
    else:
        st.info("👋 Please upload a PDF in the 'Upload Document' tab first!")

# 🧠 Generate Tab
with tab3:
    st.markdown("### 🧠 Generate Study Aids")
    st.write("Automatically generate Multiple Choice Questions (MCQs), practice questions, or a summary from your document.")
    
    if st.session_state.uploaded_files:
        pdf_choice_gen = st.selectbox("Select Document for generation", st.session_state.uploaded_files, key="gen_pdf")
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)

        # 🔸 MCQs
        with col1:
            if st.button("📝 Generate MCQs", use_container_width=True):
                with st.spinner("Crafting thoughtful MCQs..."):
                    try:
                        res = requests.get("http://127.0.0.1:8000/mcq", params={"file_name": pdf_choice_gen})
                        if res.status_code == 200:
                            mcqs = res.json().get("mcq", "")
                            formatted_mcqs = str(mcqs).replace("\\n", "<br>").replace("\n", "<br>")
                            st.markdown(f"""
                            <div class="card">
                                <h4>📝 Multiple Choice Questions</h4>
                                <div class="answer-box">
                                    {formatted_mcqs}
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.error(f"Failed to generate MCQs. Status code: {res.status_code}")
                    except Exception as e:
                        st.error(f"Error connecting to backend: {e}")

        # 🔸 Questions
        with col2:
            if st.button("❓ Generate Questions", use_container_width=True):
                with st.spinner("Generating practice questions..."):
                    try:
                        res = requests.get("http://127.0.0.1:8000/questions", params={"file_name": pdf_choice_gen})
                        if res.status_code == 200:
                            questions = res.json().get("questions", "")
                            formatted_questions = str(questions).replace("\\n", "<br>").replace("\n", "<br>")
                            st.markdown(f"""
                            <div class="card">
                                <h4>❓ Practice Questions</h4>
                                <div class="answer-box">
                                    {formatted_questions}
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.error(f"Failed to generate questions. Status code: {res.status_code}")
                    except Exception as e:
                        st.error(f"Error connecting to backend: {e}")

        # 🔸 Summary
        with col3:
            if st.button("📄 Generate Summary", use_container_width=True):
                with st.spinner("Summarizing document..."):
                    try:
                        res = requests.get("http://127.0.0.1:8000/summary", params={"file_name": pdf_choice_gen})
                        if res.status_code == 200:
                            summary = res.json().get("summary", "")
                            formatted_summary = str(summary).replace("\\n", "<br>").replace("\n", "<br>")
                            st.markdown(f"""
                            <div class="card">
                                <h4>📄 Document Summary</h4>
                                <div class="answer-box">
                                    {formatted_summary}
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.error(f"Failed to generate summary. Status code: {res.status_code}")
                    except Exception as e:
                        st.error(f"Error connecting to backend: {e}")
    else:
        st.info("👋 Please upload a PDF in the 'Upload Document' tab first!")
