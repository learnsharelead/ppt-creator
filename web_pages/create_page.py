"""
Create New Presentation Page
"""
import streamlit as st
from core.gemini_client import GeminiClient
from core.ppt_generator import PPTGenerator
from core.premium_adapter import PremiumPPTAdapter
import os
from pathlib import Path
import time

def show_create_page():
    """Create new presentation page"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("## ✨ Create New Presentation")
    st.markdown("Generate a complete presentation from your topic using AI")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Check API key
    if not st.session_state.api_key:
        st.error("🔑 Please set your API key in Settings first!")
        if st.button("Go to Settings"):
            st.session_state.current_page = 'settings'
            st.rerun()
        return
    
    # Main form
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    
    # Topic input with suggestions
    col1, col2 = st.columns([3, 1])
    
    # Handle session state for topic
    if 'prompt_topic' not in st.session_state:
        st.session_state.prompt_topic = ""
        
    with col1:
        topic = st.text_input(
            "📝 What's your presentation about?",
            value=st.session_state.prompt_topic,
            placeholder="e.g., Machine Learning Basics, Q4 Sales Report, Climate Change...",
            help="Enter your topic and AI will create a complete presentation"
        )
        # Update session state if changed manually
        if topic != st.session_state.prompt_topic:
            st.session_state.prompt_topic = topic
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("✨ Enhance Prompt", use_container_width=True):
            if topic:
                st.session_state.current_page = 'prompt'
                # prompt_topic is already in session state
                st.rerun()
    
    # Quick topic suggestions
    st.markdown("**💡 Quick Suggestions:**")
    suggestions = [
        "AI & Machine Learning Overview",
        "Digital Marketing Strategy 2024",
        "Climate Change Solutions",
        "Product Launch Presentation",
        "Team Performance Review"
    ]
    
    cols = st.columns(5)
    for idx, suggestion in enumerate(suggestions):
        with cols[idx]:
            if st.button(suggestion, key=f"suggest_{idx}", use_container_width=True):
                st.session_state.prompt_topic = suggestion
                st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Template Data Handling
    template = st.session_state.get('template_data', None)
    
    # Defaults
    def_style_idx = 0
    def_slides = 10
    def_color_idx = 0
    
    styles_list = ["Professional", "Creative", "Academic", "Business", "Minimalist", "Tech", "Vibrant", "Dark"]
    colors_list = ["Indigo Slate (Default)", "Corporate Blue", "Executive Gray", "Success Green", "Innovation Purple", "Energy Orange", "Tech Dark"]
    
    if template:
        # Style
        if template.get('style') in styles_list:
            def_style_idx = styles_list.index(template.get('style'))
            
        # Slides
        def_slides = int(template.get('slides', 10))
        
        # Color
        # Map template color names to list items if needed, or simple match
        t_color = template.get('color')
        for i, c in enumerate(colors_list):
            if t_color in c:
                def_color_idx = i
                break
    
    # Configuration options
    col1, col2, col3 = st.columns(3)
    
    with col1:
        style = st.selectbox(
            "🎨 Presentation Style",
            styles_list,
            index=def_style_idx,
            help="Choose the overall look and feel"
        )
    
    with col2:
        num_slides = st.slider(
            "📊 Number of Slides",
            min_value=5,
            max_value=25,
            value=def_slides,
            help="How many slides to generate"
        )
    
    with col3:
        emoji_level = st.select_slider(
            "😊 Emoji Intensity",
            options=["None", "Minimal", "Moderate", "Abundant"],
            value="Moderate",
            help="How many emojis to include"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)

    # Premium option (High Visibility)
    use_premium = st.checkbox(
        "✨ **Premium Design** (Recommended)",
        value=True,
        help="Use premium design matching professional reference quality (Exact Reference Match)"
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Advanced options in expander
    with st.expander("🔧 Advanced Options"):
        col1, col2 = st.columns(2)
        
        with col1:
            color_scheme = st.selectbox(
                "🎨 Color Scheme",
                colors_list,
                index=def_color_idx
            )
            
            include_research = st.checkbox(
                "🔍 Include AI Research",
                value=True,
                help="Add latest facts and statistics"
            )

        with col2:
            add_charts = st.checkbox(
                "📊 Auto-generate Charts",
                value=True,
                help="Create data visualizations where relevant"
            )
            
            speaker_notes = st.checkbox(
                "📝 Generate Speaker Notes",
                value=True,
                help="Add detailed speaker notes"
            )
            

    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Generate button
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        generate_btn = st.button(
            "🚀 Generate Presentation",
            use_container_width=True,
            type="primary",
            disabled=not topic
        )
    
    # Generation process
    if generate_btn and topic:
        st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
        st.markdown("### 🎨 Creating Your Presentation...")
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            # Check API key first
            if not st.session_state.api_key:
                st.error("❌ API Key is missing! Please set your Google Gemin API key in Settings.")
                if st.button("⚙️ Go to Settings", key="goto_settings_err"):
                    st.session_state.current_page = 'settings'
                    st.rerun()
                st.stop()

            # Initialize clients
            status_text.text("🔄 Initializing AI...")
            progress_bar.progress(10)
            time.sleep(0.5)
            
            client = GeminiClient(st.session_state.api_key)
            
            # Choose generator based on premium option
            if use_premium:
                generator = PremiumPPTAdapter()
            else:
                generator = PPTGenerator()
            
            # Generate content
            status_text.text("🧠 Generating content with AI...")
            progress_bar.progress(30)
            
            emoji_map = {'None': 0, 'Minimal': 1, 'Moderate': 2, 'Abundant': 3}
            
            structure = client.generate_presentation(
                topic=topic,
                style=style.lower(),
                num_slides=num_slides,
                emoji_level=emoji_level.lower()
            )
            
            progress_bar.progress(60)
            status_text.text("📝 Creating PowerPoint file...")
            
            # Create presentation
            color_map = {
                "Indigo Slate (Default)": "indigo_slate",
                "Corporate Blue": "corporate_blue",
                "Executive Gray": "executive_gray",
                "Success Green": "success_green",
                "Innovation Purple": "innovation_purple",
                "Energy Orange": "energy_orange",
                "Tech Dark": "tech_dark"
            }
            
            output_path = generator.create_presentation(
                structure,
                color_scheme=color_map.get(color_scheme, 'indigo_slate'),
                emoji_intensity=emoji_map.get(emoji_level, 2),
                output_path=None
            )
            
            progress_bar.progress(90)
            status_text.text("✨ Finalizing...")
            time.sleep(0.5)
            
            progress_bar.progress(100)
            status_text.text("✅ Complete!")
            
            # Save to session state
            st.session_state.generated_ppt = output_path
            st.session_state.ppt_structure = structure
            
            # Save to database
            st.session_state.db.add_history(
                topic=topic,
                filename=output_path,
                style=style.lower(),
                num_slides=num_slides,
                color_scheme=color_map.get(color_scheme, 'indigo_slate'),
                emoji_intensity=emoji_map.get(emoji_level, 2)
            )
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Success message and download
            st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
            st.success("🎉 Your presentation is ready!")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f"""
                **📊 Presentation Details:**
                - **Topic:** {topic}
                - **Style:** {style}
                - **Slides:** {num_slides}
                - **Emojis:** {emoji_level}
                """)
            
            with col2:
                # Download button
                with open(output_path, 'rb') as f:
                    st.download_button(
                        label="📥 Download Presentation",
                        data=f,
                        file_name=Path(output_path).name,
                        mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                        use_container_width=True,
                        type="primary"
                    )
                
                # Open file location
                if st.button("📂 Open File Location", use_container_width=True):
                    os.startfile(Path(output_path).parent)
            
            # Preview slides
            st.markdown("### 📄 Slide Preview")
            
            for idx, slide in enumerate(structure.slides, 1):
                with st.expander(f"Slide {idx}: {slide.title}"):
                    st.markdown(f"**Title:** {slide.title}")
                    
                    if hasattr(slide, 'subtitle') and slide.subtitle:
                        st.markdown(f"**Subtitle:** {slide.subtitle}")
                    
                    if slide.content:
                        st.markdown("**Content:**")
                        for point in slide.content:
                            st.markdown(f"- {point}")
                    
                    if slide.speaker_notes:
                        st.markdown(f"**Speaker Notes:** {slide.speaker_notes}")
            
            st.markdown('</div>', unsafe_allow_html=True)
            
        except Exception as e:
            error_msg = str(e)
            if "API Key" in error_msg or "403" in error_msg or "400" in error_msg:
                st.error("❌ Google Gemini API Error: Your API key is invalid or missing.")
                st.markdown("Please check your API key in **Settings**.")
                if st.button("⚙️ Go to Settings", key="goto_settings_err_2"):
                    st.session_state.current_page = 'settings'
                    st.rerun()
            else:
                st.error(f"❌ Error: {error_msg}")
                st.exception(e)
