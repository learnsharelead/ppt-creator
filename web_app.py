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
    /* 🍎 macOS Premium UI Design System */
    
    /* Import Inter as fallback for Systems without SF Pro */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap');
    
    :root {
        /* Palette - Apple System Colors */
        --bg-main: #FFFFFF;
        --bg-secondary: #F5F5F7;  /* Sidebar & Backgrounds */
        --accent: #0071E3;        /* IOS Blue */
        --text-headline: #1D1D1F;
        --text-body: #86868B;
        --border-subtle: #D2D2D7; /* Divider lines */
        --card-shadow: 0 4px 24px rgba(0,0,0,0.04);
        --hover-bg: rgba(0,0,0,0.04);
    }

    /* 1. Global Reset */
    .stApp {
        background-color: var(--bg-main);
        font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Inter", sans-serif;
        color: var(--text-headline);
    }
    
    /* 7. Website Navigation (No Sidebar) */
    
    /* Hide Default Streamlit Sidebar */
    [data-testid="stSidebar"], [data-testid="collapsedControl"] {
        display: none !important;
    }
    
    /* Maximize Main Content Width */
    .main .block-container {
        max-width: 100% !important;
        padding-top: 1rem !important;
        padding-left: 2rem !important;
        padding-right: 2rem !important;
    }

    /* Top Navigation Bar Container */
    .top-nav-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.8rem 2rem;
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border-bottom: 1px solid rgba(0,0,0,0.06);
        position: sticky;
        top: 0;
        z-index: 999;
        margin-top: -3rem; /* Counteract streamlit padding */
        margin-left: -2rem;
        margin-right: -2rem;
        margin-bottom: 2rem;
    }
    
    /* Navigation Icons/Links */
    .nav-link {
        color: #555;
        text-decoration: none;
        font-weight: 500;
        font-size: 0.95rem;
        padding: 8px 16px;
        border-radius: 8px;
        transition: all 0.2s;
        display: inline-flex;
        align-items: center;
        gap: 6px;
    }
    
    .nav-link:hover {
        background: rgba(0,0,0,0.04);
        color: #000;
    }
    
    .nav-link.active {
        background: rgba(0, 113, 227, 0.08);
        color: var(--accent);
        font-weight: 600;
    }
    
    /* Streamlit Buttons as Nav Items */
    div.stButton.nav-item > button {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        color: #444 !important;
        padding: 0.5rem 1rem !important;
        font-weight: 500 !important;
        font-size: 15px !important;
        margin: 0 !important;
    }
    
    div.stButton.nav-item > button:hover {
        background: rgba(0,0,0,0.04) !important;
        color: black !important;
    }
    
    div.stButton.nav-item > button p {
        font-size: 15px !important; /* Ensure emoji size is consistent */
    }

    /* Active Nav Item Indicator */
    div.stButton.nav-item.active > button {
        color: var(--accent) !important;
        background: rgba(0, 113, 227, 0.08) !important;
    }


    /* Typography */
    h1 {
        font-size: 32px !important;
        font-weight: 700 !important;
        letter-spacing: -0.015em;
        margin-bottom: 1rem;
        color: var(--text-headline);
    }
    
    h2 {
        font-size: 24px !important;
        font-weight: 600 !important;
        letter-spacing: -0.01em;
        margin-top: 2rem;
        margin-bottom: 0.8rem;
    }
    
    h3 {
        font-size: 18px !important;
        font-weight: 600;
        color: #333;
    }
    
    p {
        font-size: 15px;
        line-height: 1.5;
        color: #555;
    }

    /* 4. Cards - Minimalist White Cards */
    .glass-card, .feature-card {
        background: #FFFFFF;
        border: 1px solid rgba(0,0,0,0.06);
        border-radius: 12px;
        padding: 24px;
        box-shadow: var(--card-shadow);
        margin-bottom: 20px;
        transition: transform 0.2s cubic-bezier(0.25, 0.8, 0.25, 1);
    }
    
    .glass-card:hover, .feature-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 32px rgba(0,0,0,0.08); /* Softer, deeper shadow on hover */
        border-color: rgba(0,0,0,0.08);
    }

    /* Feature Grid Icons */
    .feature-icon {
        font-size: 32px;
        margin-bottom: 12px;
        display: block;
    }
    
    .feature-title {
        font-size: 16px;
        font-weight: 600;
        color: #111;
        margin-bottom: 6px;
    }
    
    .feature-desc {
        font-size: 13px;
        color: #666;
        line-height: 1.4;
    }
    
    /* 5. Inputs - Clean Apple Inputs */
    .stTextInput input, .stSelectbox div[data-baseweb="select"] > div, .stTextArea textarea {
        background-color: #FFFFFF !important;
        border: 1px solid #D2D2D7 !important; /* System gray border */
        border-radius: 8px !important;
        padding: 8px 12px;
        font-size: 14px;
        color: #1D1D1F !important;
        box-shadow: 0 1px 2px rgba(0,0,0,0.02);
    }
    
    /* Input Focus */
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 3px rgba(0, 113, 227, 0.15) !important;
        outline: none;
    }

    /* 6. Buttons - Native Pills */
    .stButton > button {
        border-radius: 999px; /* Pill */
        border: 1px solid #E5E5E5;
        background: #FFFFFF;
        color: #1D1D1F;
        font-weight: 500;
        font-size: 14px;
        padding: 6px 16px;
        box-shadow: 0 1px 2px rgba(0,0,0,0.04);
        transition: all 0.15s ease;
    }
    
    .stButton > button:hover {
        background: #F5F5F7;
        border-color: #D2D2D7;
        color: #000;
    }
    
    /* Primary Button (Blue) */
    .stButton > button[kind="primary"] {
        background: var(--accent);
        color: #FFF;
        border: 1px solid transparent;
        box-shadow: 0 2px 4px rgba(0, 113, 227, 0.2);
    }
    
    .stButton > button[kind="primary"]:hover {
        background: #0062C4; /* Darker blue */
        box-shadow: 0 4px 8px rgba(0, 113, 227, 0.3);
        color: #FFF;
    }
    
    /* Hero Section - Clean */
    .hero-section {
        background: #FBFBFD; /* Very subtle warm gray */
        border-radius: 16px;
        padding: 48px 24px;
        text-align: center;
        border: 1px solid rgba(0,0,0,0.04);
        margin-bottom: 32px;
    }
    
    .hero-title {
        font-size: 42px;
        letter-spacing: -0.02em;
        background: linear-gradient(135deg, #1D1D1F 0%, #444 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 8px;
    }




    /* Utilities & Animations */
    .fade-in {
        animation: fadeIn 0.5s ease-out forwards;
        opacity: 0;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .download-button {
        display: inline-block;
        background: var(--accent-blue);
        color: white !important;
        text-decoration: none;
        padding: 0.6rem 1.5rem;
        border-radius: 999px;
        font-weight: 500;
        margin-top: 1rem;
        transition: all 0.2s;
        box-shadow: 0 4px 12px rgba(10, 132, 255, 0.3);
    }
    
    .download-button:hover {
        background: #0071e3;
        transform: scale(1.02);
        box-shadow: 0 6px 16px rgba(10, 132, 255, 0.4);
    }

    /* Utilities */
    .fade-in {
        animation: fadeIn 0.4s ease-out forwards;
        opacity: 0;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .download-button {
        display: inline-block;
        background: var(--accent);
        color: white !important;
        text-decoration: none;
        padding: 10px 24px;
        border-radius: 999px;
        font-weight: 500;
        margin-top: 16px;
        transition: all 0.2s;
        box-shadow: 0 2px 5px rgba(0, 113, 227, 0.3);
    }
    
    .download-button:hover {
        background: #0062C4;
        box-shadow: 0 4px 8px rgba(0, 113, 227, 0.4);
        transform: translateY(-1px);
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

# Top Navigation System
def render_top_nav():
    st.markdown('<div style="margin-bottom: 2rem;"></div>', unsafe_allow_html=True)
    
    # Layout: Logo (2) | Nav Items (9) | Settings (1)
    col_logo, col_nav, col_settings = st.columns([1.5, 9, 1])
    
    with col_logo:
        st.markdown(f"""
        <div style="display: flex; align-items: center; gap: 8px; cursor: pointer;" onclick="window.parent.postMessage({{type: 'streamlit:setComponentValue', value: 'home'}}, '*')">
            <div style="font-size: 24px;">🎨</div>
            <div style="font-weight: 700; font-size: 16px; color: var(--text-headline); white-space: nowrap;">PPT Gen</div>
        </div>
        """, unsafe_allow_html=True)

    with col_nav:
        # Define clean nav structure
        nav_items = [
            ("🏠 Home", "home"),
            ("✨ Create", "create"),
            ("📚 Templates", "templates"),
            ("📥 Import", "import"),
            ("🔄 Update", "update"),
            ("📊 Charts", "charts"),
            ("🎤 Audio", "audio"),
            ("🌐 Langs", "language")
        ]
        
        # Create columns for nav items
        cols = st.columns(len(nav_items))
        
        for i, (label, page) in enumerate(nav_items):
            with cols[i]:
                # Visual highlight for active page
                is_active = st.session_state.current_page == page
                if st.button(label, key=f"top_nav_{page}", use_container_width=True, type="primary" if is_active else "secondary"):
                    st.session_state.current_page = page
                    st.rerun()

    with col_settings:
        is_active = st.session_state.current_page == 'settings'
        if st.button("⚙️", key="top_nav_settings", type="primary" if is_active else "secondary"):
            st.session_state.current_page = 'settings'
            st.rerun()

    st.markdown("---")

# Render Navigation
render_top_nav()

# API Status (Compact)
if not st.session_state.api_key:
    st.warning("⚠️ API Key Missing. Go to Settings to configure.")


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
    
    # Quick Start - Clean Action Area
    st.markdown('<div class="glass-card fade-in" style="margin-top: 2rem;">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### 🚀 Ready to create?")
        st.markdown("Generate your first AI presentation in seconds.")
        if st.button("✨ Start Creating", use_container_width=True, type="primary"):
            st.session_state.current_page = 'create'
            st.rerun()
            
    with col2:
        st.markdown("### 📤 Have a PPT?")
        st.markdown("Improve existing slides with AI enhancements.")
        if st.button("🔄 Enhance PPT", use_container_width=True):
            st.session_state.current_page = 'update'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Recent Generations
    try:
        history = st.session_state.db.get_history(limit=5)
    except:
        history = []
        
    if history:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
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

