"""
Settings Page
"""
import streamlit as st
import os
from pathlib import Path

def show_settings_page():
    """Settings and configuration page"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("## ⚙️ Settings")
    st.markdown("Configure your AI PowerPoint Generator")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # API Key Section
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🔑 API Configuration")
    
    st.markdown("""
    This application uses **Google Gemini AI** to generate content.
    
    **Get your free API key:**
    1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
    2. Sign in with your Google account
    3. Click "Create API Key"
    4. Copy and paste it below
    """)
    
    current_key = st.session_state.api_key or ""
    masked_key = current_key[:8] + "..." + current_key[-4:] if current_key and len(current_key) > 12 else ""
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        new_key = st.text_input(
            "API Key",
            value=masked_key if current_key else "",
            type="password",
            placeholder="Enter your Google Gemini API key"
        )
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("💾 Save Key", use_container_width=True, type="primary"):
            if new_key and new_key != masked_key:
                st.session_state.api_key = new_key
                
                # Save to .env file
                env_path = Path(".env")
                with open(env_path, 'w') as f:
                    f.write(f"GOOGLE_API_KEY={new_key}\n")
                
                st.success("✅ API key saved successfully!")
                st.rerun()
    
    if current_key:
        st.success("✅ API key is configured")
    else:
        st.warning("⚠️ No API key set. Some features will be disabled.")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Default Settings
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🎨 Default Preferences")
    
    col1, col2 = st.columns(2)
    
    with col1:
        default_style = st.selectbox(
            "Default Style",
            ["Professional", "Creative", "Academic", "Business", "Minimalist", "Tech", "Vibrant", "Dark"],
            index=0
        )
        
        default_color = st.selectbox(
            "Default Color Scheme",
            ["Indigo Slate", "Corporate Blue", "Executive Gray", "Success Green", "Innovation Purple", "Energy Orange", "Tech Dark"],
            index=0
        )
    
    with col2:
        default_slides = st.slider(
            "Default Slide Count",
            min_value=5,
            max_value=25,
            value=10
        )
        
        default_emoji = st.select_slider(
            "Default Emoji Level",
            options=["None", "Minimal", "Moderate", "Abundant"],
            value="Moderate"
        )
    
    if st.button("💾 Save Preferences", use_container_width=True):
        # Save preferences to database
        st.session_state.db.save_setting('default_style', default_style)
        st.session_state.db.save_setting('default_color', default_color)
        st.session_state.db.save_setting('default_slides', str(default_slides))
        st.session_state.db.save_setting('default_emoji', default_emoji)
        st.success("✅ Preferences saved!")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Output Settings
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 📁 Output Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        output_dir = st.text_input(
            "Output Directory",
            value="output",
            help="Where to save generated presentations"
        )
        
        auto_open = st.checkbox(
            "Auto-open after generation",
            value=True,
            help="Automatically open the file after creation"
        )
    
    with col2:
        filename_format = st.selectbox(
            "Filename Format",
            [
                "topic_timestamp",
                "topic_only",
                "timestamp_topic",
                "custom"
            ]
        )
        
        keep_history = st.checkbox(
            "Keep generation history",
            value=True,
            help="Save history of all generated presentations"
        )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Advanced Settings
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🔧 Advanced Settings")
    
    with st.expander("AI Model Settings"):
        col1, col2 = st.columns(2)
        
        with col1:
            temperature = st.slider(
                "Creativity (Temperature)",
                min_value=0.0,
                max_value=2.0,
                value=0.7,
                step=0.1,
                help="Higher = more creative, Lower = more focused"
            )
        
        with col2:
            max_tokens = st.number_input(
                "Max Tokens",
                min_value=1000,
                max_value=32000,
                value=8000,
                step=1000,
                help="Maximum length of AI response"
            )
    
    with st.expander("Performance Settings"):
        col1, col2 = st.columns(2)
        
        with col1:
            cache_enabled = st.checkbox(
                "Enable caching",
                value=True,
                help="Cache AI responses for faster generation"
            )
        
        with col2:
            parallel_processing = st.checkbox(
                "Parallel processing",
                value=False,
                help="Process multiple slides simultaneously (experimental)"
            )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Data Management
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🗄️ Data Management")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🗑️ Clear History", use_container_width=True):
            st.session_state.db.clear_history()
            st.success("✅ History cleared!")
    
    with col2:
        if st.button("📤 Export Settings", use_container_width=True):
            st.info("Settings export feature coming soon!")
    
    with col3:
        if st.button("📥 Import Settings", use_container_width=True):
            st.info("Settings import feature coming soon!")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # About Section
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### ℹ️ About")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **AI PowerPoint Generator**
        
        Version: 2.0.0  
        Build: Web Interface
        
        Created with ❤️ using:
        - Google Gemini AI
        - Streamlit
        - python-pptx
        """)
    
    with col2:
        st.markdown("""
        **Quick Links**
        
        - [📖 Documentation](https://github.com/yourusername/ppt-creator)
        - [🐛 Report Bug](https://github.com/yourusername/ppt-creator/issues)
        - [💡 Feature Request](https://github.com/yourusername/ppt-creator/issues)
        - [⭐ Star on GitHub](https://github.com/yourusername/ppt-creator)
        """)
    
    st.markdown('</div>', unsafe_allow_html=True)
