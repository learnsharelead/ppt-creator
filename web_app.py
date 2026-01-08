"""
🎨 AI PowerPoint Generator - Streamlit Web Interface
Beautiful, modern web app with premium design
"""
import streamlit as st
import os
# Force reload match
from pathlib import Path
import base64
from io import BytesIO
import time
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI PowerPoint Generator",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/yourusername/ppt-creator',
        'Report a bug': "https://github.com/yourusername/ppt-creator/issues",
        'About': "# AI PowerPoint Generator\nCreate stunning presentations with AI!"
    }
)

# Import core modules
from core.gemini_client import GeminiClient
from core.ppt_generator import PPTGenerator
from core.ppt_updater import PPTUpdater
from core.prompt_engine import PromptEngine
from core.research_assistant import ResearchAssistant
from core.emoji_manager import EmojiManager
from core.infographic_engine import InfographicEngine
from core.database import DatabaseManager

# Initialize session state
if 'initialized' not in st.session_state:
    st.session_state.initialized = True
    st.session_state.api_key = os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')
    st.session_state.current_page = 'home'
    st.session_state.generated_ppt = None
    st.session_state.ppt_structure = None
    st.session_state.uploaded_file = None
    st.session_state.theme = 'dark'
    st.session_state.db = DatabaseManager()
    st.session_state.emoji_manager = EmojiManager()
    st.session_state.prompt_engine = PromptEngine()

# Custom CSS for premium design
def load_custom_css():
    st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Poppins:wght@300;400;500;600;700;800&display=swap');
    
    /* Root Variables */
    :root {
        --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        --secondary-gradient: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        --success-gradient: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        --dark-bg: #0f0f23;
        --card-bg: rgba(255, 255, 255, 0.05);
        --glass-bg: rgba(255, 255, 255, 0.08);
        --text-primary: #ffffff;
        --text-secondary: #b4b4b4;
        --border-color: rgba(255, 255, 255, 0.1);
        --shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.1);
        --shadow-md: 0 4px 16px rgba(0, 0, 0, 0.2);
        --shadow-lg: 0 8px 32px rgba(0, 0, 0, 0.3);
        --shadow-glow: 0 0 20px rgba(102, 126, 234, 0.3);
    }
    
    /* Global Styles */
    .stApp {
        background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 50%, #0f0f23 100%);
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main Container */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }
    
    /* Hero Section */
    .hero-section {
        background: var(--primary-gradient);
        border-radius: 24px;
        padding: 3rem 2rem;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: var(--shadow-lg);
        position: relative;
        overflow: hidden;
    }
    
    .hero-section::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        animation: rotate 20s linear infinite;
    }
    
    @keyframes rotate {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    .hero-title {
        font-family: 'Poppins', sans-serif;
        font-size: 3.5rem;
        font-weight: 800;
        color: white;
        margin-bottom: 1rem;
        text-shadow: 0 4px 12px rgba(0,0,0,0.3);
        position: relative;
        z-index: 1;
    }
    
    .hero-subtitle {
        font-size: 1.3rem;
        color: rgba(255, 255, 255, 0.9);
        margin-bottom: 0;
        position: relative;
        z-index: 1;
    }
    
    /* Glass Card */
    .glass-card {
        background: var(--glass-bg);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid var(--border-color);
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        box-shadow: var(--shadow-md);
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-lg), var(--shadow-glow);
        border-color: rgba(102, 126, 234, 0.3);
    }
    
    /* Feature Cards */
    .feature-card {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        transition: all 0.3s ease;
        cursor: pointer;
        height: 100%;
    }
    
    .feature-card:hover {
        background: var(--glass-bg);
        transform: translateY(-8px);
        box-shadow: var(--shadow-lg);
        border-color: rgba(102, 126, 234, 0.5);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
        display: block;
    }
    
    .feature-title {
        font-size: 1.3rem;
        font-weight: 600;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
    }
    
    .feature-desc {
        font-size: 0.95rem;
        color: var(--text-secondary);
        line-height: 1.6;
    }
    
    /* Buttons */
    .stButton > button {
        background: var(--primary-gradient);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: var(--shadow-sm);
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: var(--shadow-md), var(--shadow-glow);
    }
    
    /* Input Fields */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > select {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        color: var(--text-primary);
        padding: 0.75rem 1rem;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus,
    .stSelectbox > div > div > select:focus {
        border-color: rgba(102, 126, 234, 0.5);
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Sidebar */
    .css-1d391kg, [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a3e 0%, #0f0f23 100%);
    }
    
    .sidebar-content {
        padding: 1rem;
    }
    
    .nav-button {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 1rem;
        margin-bottom: 0.75rem;
        cursor: pointer;
        transition: all 0.3s ease;
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }
    
    .nav-button:hover {
        background: var(--glass-bg);
        border-color: rgba(102, 126, 234, 0.5);
        transform: translateX(4px);
    }
    
    .nav-button.active {
        background: var(--primary-gradient);
        border-color: transparent;
    }
    
    /* File Uploader */
    .stFileUploader {
        background: var(--card-bg);
        border: 2px dashed var(--border-color);
        border-radius: 16px;
        padding: 2rem;
        transition: all 0.3s ease;
    }
    
    .stFileUploader:hover {
        border-color: rgba(102, 126, 234, 0.5);
        background: var(--glass-bg);
    }
    
    /* Progress Bar */
    .stProgress > div > div > div {
        background: var(--primary-gradient);
        border-radius: 10px;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 0.75rem 1.5rem;
        color: var(--text-secondary);
        font-weight: 500;
    }
    
    .stTabs [aria-selected="true"] {
        background: var(--primary-gradient);
        color: white;
        border-color: transparent;
    }
    
    /* Success/Error Messages */
    .stSuccess, .stError, .stWarning, .stInfo {
        border-radius: 12px;
        padding: 1rem;
        border: none;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        background: var(--primary-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 1rem;
        font-weight: 600;
    }
    
    /* Download Button */
    .download-button {
        background: var(--success-gradient);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 1rem 2rem;
        font-weight: 600;
        font-size: 1.1rem;
        text-align: center;
        text-decoration: none;
        display: inline-block;
        transition: all 0.3s ease;
        box-shadow: var(--shadow-md);
    }
    
    .download-button:hover {
        transform: translateY(-2px);
        box-shadow: var(--shadow-lg);
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 0.6s ease-out;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
    
    .pulse {
        animation: pulse 2s ease-in-out infinite;
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--dark-bg);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--primary-gradient);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 2rem;
        }
        
        .hero-subtitle {
            font-size: 1rem;
        }
        
        .glass-card {
            padding: 1.5rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)

# Load custom CSS
load_custom_css()

# Helper function to get file download link
def get_download_link(file_path, filename):
    """Generate a download link for a file"""
    with open(file_path, 'rb') as f:
        data = f.read()
    b64 = base64.b64encode(data).decode()
    return f'<a href="data:application/vnd.openxmlformats-officedocument.presentationml.presentation;base64,{b64}" download="{filename}" class="download-button">📥 Download Presentation</a>'

# Sidebar Navigation
with st.sidebar:
    st.markdown('<div class="sidebar-content">', unsafe_allow_html=True)
    
    # Logo and Title
    st.markdown("""
        <div style="text-align: center; padding: 1rem 0 2rem 0;">
            <div style="font-size: 3rem; margin-bottom: 0.5rem;">🎨</div>
            <div style="font-size: 1.5rem; font-weight: 700; background: var(--primary-gradient); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                AI PPT Generator
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Navigation
    st.markdown("### 🧭 Navigation")
    
    pages = {
        '🏠 Home': 'home',
        '✨ Create New': 'create',
        '📥 Import': 'import',
        '🔄 Update PPT': 'update',
        '🎯 Prompt Studio': 'prompt',
        '🔍 Research': 'research',
        '📊 Charts': 'charts',
        '📚 Templates': 'templates',
        '🌐 Languages': 'language',
        '🎤 Audio': 'audio',
        '⚙️ Settings': 'settings'
    }
    
    for label, page_id in pages.items():
        if st.button(label, key=f"nav_{page_id}", use_container_width=True):
            st.session_state.current_page = page_id
            st.rerun()
    
    st.markdown("---")
    
    # Quick Stats
    st.markdown("### 📊 Quick Stats")
    try:
        history = st.session_state.db.get_history(limit=100)
    except:
        history = []
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total PPTs", len(history))
    with col2:
        try:
            templates = st.session_state.db.get_templates()
        except:
            templates = []
        st.metric("Templates", len(templates))
    
    st.markdown("---")
    
    # API Status
    if st.session_state.api_key:
        st.success("✅ API Connected")
    else:
        st.error("❌ API Key Missing")
        if st.button("🔑 Set API Key", use_container_width=True):
            st.session_state.current_page = 'settings'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

# Main Content Area
def show_home():
    """Home page with hero section and features"""
    
    # Hero Section
    st.markdown("""
        <div class="hero-section fade-in">
            <h1 class="hero-title">🎨 AI PowerPoint Generator</h1>
            <p class="hero-subtitle">Create stunning presentations in seconds with the power of AI</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Feature Cards
    st.markdown("## ✨ What You Can Do")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="feature-card fade-in">
                <span class="feature-icon">🚀</span>
                <div class="feature-title">Create from Scratch</div>
                <div class="feature-desc">Generate complete presentations from simple prompts using AI</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="feature-card fade-in" style="animation-delay: 0.1s;">
                <span class="feature-icon">✨</span>
                <div class="feature-title">Enhance Existing</div>
                <div class="feature-desc">Upload your PPT and let AI make it awesome with smart improvements</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="feature-card fade-in" style="animation-delay: 0.2s;">
                <span class="feature-icon">🎯</span>
                <div class="feature-title">Smart Templates</div>
                <div class="feature-desc">Choose from professional templates for any industry or occasion</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="feature-card fade-in" style="animation-delay: 0.3s;">
                <span class="feature-icon">🔍</span>
                <div class="feature-title">AI Research</div>
                <div class="feature-desc">Get latest facts, statistics, and insights for your topic</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="feature-card fade-in" style="animation-delay: 0.4s;">
                <span class="feature-icon">📊</span>
                <div class="feature-title">Beautiful Charts</div>
                <div class="feature-desc">Create professional infographics and data visualizations</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="feature-card fade-in" style="animation-delay: 0.5s;">
                <span class="feature-icon">😊</span>
                <div class="feature-title">Smart Emojis</div>
                <div class="feature-desc">1000+ context-aware emojis to make presentations engaging</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # NEW FEATURES ROW
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="feature-card fade-in" style="animation-delay: 0.6s;">
                <span class="feature-icon">📥</span>
                <div class="feature-title">Import Anything</div>
                <div class="feature-desc">Convert PDFs, Word docs, URLs into presentations instantly</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="feature-card fade-in" style="animation-delay: 0.7s;">
                <span class="feature-icon">🌐</span>
                <div class="feature-title">35+ Languages</div>
                <div class="feature-desc">Create and translate presentations in any language</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="feature-card fade-in" style="animation-delay: 0.8s;">
                <span class="feature-icon">🎤</span>
                <div class="feature-title">Audio Narration</div>
                <div class="feature-desc">Generate AI voice narration for your slides</div>
            </div>
        """, unsafe_allow_html=True)
    
    # Quick Start
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("## 🚀 Quick Start")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        **Get started in 3 simple steps:**
        
        1. 🔑 **Set your API key** in Settings (one-time setup)
        2. ✨ **Choose Create New** or Upload existing PPT
        3. 🎨 **Let AI work its magic** and download your presentation!
        
        No design skills needed. No hours of work. Just beautiful presentations, instantly.
        """)
    
    with col2:
        if st.button("🚀 Create Your First PPT", use_container_width=True, type="primary"):
            st.session_state.current_page = 'create'
            st.rerun()
        
        if st.button("📤 Upload & Enhance", use_container_width=True):
            st.session_state.current_page = 'update'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Recent Generations
    if history:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
        st.markdown("## 📜 Recent Generations")
        
        for item in history[:5]:
            with st.expander(f"📄 {item['topic']} - {item['timestamp'][:10]}"):
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.write(f"**Style:** {item['style']}")
                with col2:
                    st.write(f"**Slides:** {item['num_slides']}")
                with col3:
                    st.write(f"**Emojis:** {item['emoji_level']}")
        
        st.markdown('</div>', unsafe_allow_html=True)

# Import other page functions
from web_pages.create_page import show_create_page
from web_pages.update_page import show_update_page
from web_pages.prompt_page import show_prompt_page
from web_pages.research_page import show_research_page
from web_pages.charts_page import show_charts_page
from web_pages.templates_page import show_templates_page
from web_pages.settings_page import show_settings_page
from web_pages.import_page import show_import_page
from web_pages.audio_page import show_audio_page
from web_pages.language_page import show_language_page

# Route to appropriate page
if st.session_state.current_page == 'home':
    show_home()
elif st.session_state.current_page == 'create':
    show_create_page()
elif st.session_state.current_page == 'import':
    show_import_page()
elif st.session_state.current_page == 'update':
    show_update_page()
elif st.session_state.current_page == 'prompt':
    show_prompt_page()
elif st.session_state.current_page == 'research':
    show_research_page()
elif st.session_state.current_page == 'charts':
    show_charts_page()
elif st.session_state.current_page == 'templates':
    show_templates_page()
elif st.session_state.current_page == 'language':
    show_language_page()
elif st.session_state.current_page == 'audio':
    show_audio_page()
elif st.session_state.current_page == 'settings':
    show_settings_page()

