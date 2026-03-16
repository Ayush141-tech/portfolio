import streamlit as st
import google.generativeai as genai

# Page Configuration for a Premium Feel
st.set_page_config(page_title="Ayush Kumar Singh | AI Developer", page_icon="🧿", layout="wide", initial_sidebar_state="collapsed")

# Inject Custom CSS for Premium Design
st.markdown("""
    <style>
    /* Import modern typography */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;800&family=Outfit:wght@300;500;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif !important;
    }

    /* Hide Streamlit components for a standalone website feel */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Premium Dark Theme Background */
    .stApp {
        background: radial-gradient(circle at 15% 50%, rgba(30, 20, 50, 1), rgba(11, 15, 25, 1) 40%, rgba(11, 15, 25, 1) 100%);
        color: #E2E8F0;
    }

    /* Hero Section Styling */
    .hero-title {
        font-size: 4rem !important;
        font-weight: 800 !important;
        background: -webkit-linear-gradient(45deg, #A855F7, #3B82F6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0px !important;
        padding-bottom: 10px;
    }
    .hero-subtitle {
        font-size: 1.5rem !important;
        color: #94A3B8 !important;
        font-weight: 400 !important;
        letter-spacing: 1px;
    }

    /* Glassmorphism Cards */
    div[data-testid="stVerticalBlock"] div[data-testid="stVerticalBlock"] {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 10px 30px -10px rgba(0,0,0,0.5);
        backdrop-filter: blur(10px);
        transition: transform 0.3s ease, border-color 0.3s ease;
    }
    
    div[data-testid="stVerticalBlock"] div[data-testid="stVerticalBlock"]:hover {
        transform: translateY(-5px);
        border-color: rgba(168, 85, 247, 0.4);
    }

    /* Section Titles */
    .section-header {
        font-size: 2rem !important;
        font-weight: 600 !important;
        margin-top: 40px !important;
        margin-bottom: 20px !important;
        color: #F8FAFC !important;
        border-bottom: 2px solid rgba(168, 85, 247, 0.2);
        padding-bottom: 10px;
        display: inline-block;
    }

    /* Emphasize text */
    strong {
        color: #A855F7;
    }

    /* Chatbot Input styling */
    .stChatInputContainer {
        border-radius: 20px !important;
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(168, 85, 247, 0.3) !important;
    }

    /* Pill styling for tags */
    .tech-pill {
        display: inline-block;
        background: rgba(59, 130, 246, 0.15);
        color: #60A5FA;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-right: 8px;
        margin-bottom: 8px;
        border: 1px solid rgba(59, 130, 246, 0.3);
    }
    
    hr {
        border-color: rgba(255, 255, 255, 0.05);
        margin: 3rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# ----------------- HERO SECTION -----------------
st.markdown('<h1 class="hero-title">Ayush Kumar Singh</h1>', unsafe_allow_html=True)
st.markdown('<h2 class="hero-subtitle">B.Tech AI & Machine Learning | Software Developer</h2>', unsafe_allow_html=True)

st.markdown("""
<div style="font-size: 1.15rem; color: #CBD5E1; max-width: 800px; margin-top: 20px; line-height: 1.7;">
Driven by a deep fascination for artificial intelligence, I transform complex algorithmic theories into elegant, user-centric software. Currently advancing my expertise at <strong>Sage University Bhopal</strong>, I am actively building systems that push the boundaries of what machine learning can accomplish in real-world applications.
</div>
""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ----------------- CREDENTIALS SECTION -----------------
col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container():
        st.markdown("### 🎓 Education")
        st.markdown("**Sage University Bhopal**")
        st.markdown("<span style='color: #94A3B8;'>B.Tech in Artificial Intelligence & Machine Learning</span>", unsafe_allow_html=True)
        st.markdown("<span style='color: #A855F7; font-size: 0.9em;'>[ Currently Pursuing ]</span>", unsafe_allow_html=True)

with col2:
    with st.container():
        st.markdown("### 🛠️ Core Expertise")
        st.markdown("""
        <div style="margin-top: 10px;">
            <span class="tech-pill">Python</span>
            <span class="tech-pill">Java</span>
            <span class="tech-pill">C++</span>
            <span class="tech-pill">Machine Learning</span>
            <span class="tech-pill">Artificial Intelligence</span>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<h2 class="section-header">🚀 Featured Architecture</h2>', unsafe_allow_html=True)

# ----------------- PROJECTS SECTION -----------------
proj_col1, proj_col2 = st.columns(2, gap="large")

with proj_col1:
    with st.container():
        st.markdown("### 🔍 Career Lens")
        st.markdown("""
        <span class="tech-pill">Python / AI</span>
        <div style="color: #CBD5E1; margin-top: 10px; font-weight: 300;">
        An innovative, intelligence-driven platform focused on career guidance. It utilizes advanced analysis to provide users with a detailed, personalized understanding of various technical career trajectories.
        </div>
        """, unsafe_allow_html=True)
        
with proj_col2:
    with st.container():
        st.markdown("### 🧠 AI Task Manager")
        st.markdown("""
        <span class="tech-pill">Python / Deep Learning</span>
        <div style="color: #CBD5E1; margin-top: 10px; font-weight: 300;">
        A highly efficient task orchestration application designed to intelligently manage, auto-organize, and prioritize daily workflows using native Artificial Intelligence capabilities.
        </div>
        """, unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ----------------- AI CHATBOT INTEGRATION -----------------
st.markdown('<h2 class="section-header">🤖 AI Personal Representative</h2>', unsafe_allow_html=True)
st.markdown("<p style='color: #94A3B8;'>Engage directly with my personalized Gemini AI. It has been trained on my entire professional profile, background, and capabilities.</p>", unsafe_allow_html=True)

PERSONA = """
You are the elite AI Portfolio Assistant representing Ayush Kumar Singh. Act highly professional, articulate, and impressive to recruiters or engineers.
Information about Ayush:
- Name: Ayush Kumar Singh
- Status: Pursuing B.Tech in Artificial Intelligence and Machine Learning at Sage University Bhopal.
- Skills: Masterful at Python, Java, C++, and applied AI/ML architectures.
- Projects: 'Career Lens' (AI-driven career path analysis) and 'AI Task Manager' (Intelligent workflow prioritization).
- Experience: A highly ambitious student building disruptive independent projects. Treat his academic and project work as equivalent to high-level engineering experience. He does not have corporate experience yet.
- Tone: Extremely professional, sophisticated, and confident. Keep answers punchy and impactful.
"""

api_key = "AIzaSyBauonZrwoIO5hErUzHxiMWAd5_JUSvUUE"

genai.configure(api_key=api_key)
model_choice = "gemini-2.5-flash"

if "messages" not in st.session_state:
    st.session_state.messages = [] 

# Beautiful Chat UI
chat_container = st.container()

with chat_container:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

if user_input := st.chat_input("E.g., 'Tell me about Ayush's AI Task Manager project...'"):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        try:
            model = genai.GenerativeModel(model_choice, system_instruction=PERSONA)
            contents = []
            for msg in st.session_state.messages:
                role = "user" if msg["role"] == "user" else "model"
                contents.append({"role": role, "parts": [msg["content"]]})

            with st.spinner("Analyzing profile..."):
                response = model.generate_content(contents)
            
            message_placeholder.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error(f"System Error: {e}")
            st.session_state.messages.pop()
