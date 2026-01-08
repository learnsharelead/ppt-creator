"""
Update Existing PPT Page
"""
import streamlit as st
from core.ppt_updater import PPTUpdater
from core.premium_enhancer import PremiumEnhancer, enhance_to_premium
from core.gemini_client import GeminiClient
import os
from pathlib import Path
import time

def show_update_page():
    """Update existing PPT page"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("## 🔄 Update Existing Presentation")
    st.markdown("Upload your PowerPoint and let AI make it awesome!")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Check API key
    if not st.session_state.api_key:
        st.error("🔑 Please set your API key in Settings first!")
        if st.button("Go to Settings"):
            st.session_state.current_page = 'settings'
            st.rerun()
        return
    
    # File upload
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 📤 Upload Your Presentation")
    
    uploaded_file = st.file_uploader(
        "Choose a PowerPoint file",
        type=['pptx'],
        help="Upload your existing .pptx file to enhance it with AI"
    )
    
    if uploaded_file:
        # Save uploaded file
        upload_dir = Path("data/uploads")
        upload_dir.mkdir(parents=True, exist_ok=True)
        
        file_path = upload_dir / uploaded_file.name
        with open(file_path, 'wb') as f:
            f.write(uploaded_file.getbuffer())
        
        st.success(f"✅ Uploaded: {uploaded_file.name}")
        st.session_state.uploaded_file = str(file_path)
        
        # File info
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("File Name", uploaded_file.name)
        with col2:
            st.metric("File Size", f"{uploaded_file.size / 1024:.1f} KB")
        with col3:
            st.metric("Status", "Ready")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Enhancement options
    if st.session_state.uploaded_file:
        st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
        st.markdown("### ✨ Enhancement Options")
        
        # Premium design option at the top
        use_premium = st.checkbox(
            "✨ **Premium Design** (Recommended)",
            value=True,
            help="Transform to premium quality matching professional reference"
        )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**🎨 Design Enhancements**")
            improve_design = st.checkbox("Improve visual design", value=True)
            add_emojis = st.checkbox("Add smart emojis", value=True)
            enhance_colors = st.checkbox("Optimize color scheme", value=True)
            add_backgrounds = st.checkbox("Add premium backgrounds", value=True)
        
        with col2:
            st.markdown("**📝 Content Enhancements**")
            improve_content = st.checkbox("Enhance text content", value=True)
            add_notes = st.checkbox("Generate speaker notes", value=True)
            add_charts = st.checkbox("Add data visualizations", value=False)
            fix_formatting = st.checkbox("Fix formatting issues", value=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Style selection
        col1, col2 = st.columns(2)
        
        with col1:
            target_style = st.selectbox(
                "🎯 Target Style",
                [
                    "Keep Original",
                    "Professional",
                    "Creative",
                    "Academic",
                    "Business",
                    "Minimalist",
                    "Tech",
                    "Vibrant"
                ]
            )
        
        with col2:
            emoji_intensity = st.select_slider(
                "😊 Emoji Level",
                options=["None", "Minimal", "Moderate", "Abundant"],
                value="Moderate"
            )
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Preview changes
        st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
        st.markdown("### 🔍 Preview Changes")
        
        if st.button("👁️ Analyze & Preview", use_container_width=True):
            with st.spinner("Analyzing your presentation..."):
                try:
                    # Initialize updater and load presentation
                    client = GeminiClient(st.session_state.api_key)
                    updater = PPTUpdater(gemini_client=client, emoji_manager=st.session_state.emoji_manager)
                    presentation_info = updater.load_presentation(st.session_state.uploaded_file)
                    analysis = updater.get_enhancement_summary()
                    
                    st.success("✅ Analysis complete!")
                    
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.metric("Total Slides", analysis.get('total_slides', 0))
                    with col2:
                        st.metric("Needs Emojis", analysis.get('titles_without_emoji', 0))
                    with col3:
                        st.metric("Needs Notes", analysis.get('slides_without_notes', 0))
                    with col4:
                        st.metric("Has Content", analysis.get('slides_with_content', 0))
                    
                    # Show what will be enhanced
                    st.markdown("**📋 Planned Enhancements:**")
                    
                    enhancements = []
                    if improve_design:
                        enhancements.append("✨ Visual design improvements")
                    if add_emojis:
                        enhancements.append(f"😊 Smart emoji additions ({analysis.get('titles_without_emoji', 0)} slides)")
                    if enhance_colors:
                        enhancements.append("🎨 Color scheme optimization")
                    if add_backgrounds:
                        enhancements.append("🖼️ Premium backgrounds")
                    if improve_content:
                        enhancements.append("📝 Content enhancement")
                    if add_notes:
                        enhancements.append(f"📄 Speaker notes generation ({analysis.get('slides_without_notes', 0)} slides)")
                    if fix_formatting:
                        enhancements.append("🔧 Formatting fixes")
                    
                    for enhancement in enhancements:
                        st.markdown(f"- {enhancement}")
                    
                except Exception as e:
                    st.error(f"❌ Error analyzing file: {str(e)}")
                    st.exception(e)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Enhance button
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            enhance_btn = st.button(
                "🚀 Enhance Presentation",
                use_container_width=True,
                type="primary"
            )
        
        # Enhancement process
        if enhance_btn:
            st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
            st.markdown("### 🎨 Enhancing Your Presentation...")
            
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            try:
                # Initialize
                status_text.text("🔄 Initializing...")
                progress_bar.progress(10)
                time.sleep(0.5)
                
                # Generate output path
                output_dir = Path("output")
                output_dir.mkdir(exist_ok=True)
                original_name = Path(st.session_state.uploaded_file).stem
                
                if use_premium:
                    # Use Premium Enhancer for best quality
                    status_text.text("✨ Applying Premium Design...")
                    progress_bar.progress(30)
                    
                    enhancer = PremiumEnhancer()
                    enhancer.load(st.session_state.uploaded_file)
                    
                    status_text.text("🎨 Transforming to premium quality...")
                    progress_bar.progress(60)
                    
                    num_enhanced = enhancer.enhance_all_slides()
                    
                    status_text.text("💾 Saving premium presentation...")
                    progress_bar.progress(90)
                    
                    output_path = output_dir / f"{original_name}_premium.pptx"
                    saved_path = enhancer.save(str(output_path))
                    
                    progress_bar.progress(100)
                    status_text.text("✅ Complete!")
                    
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Success
                    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
                    st.success("🎉 Your presentation has been transformed to PREMIUM quality!")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown(f"""
                        **📊 Premium Enhancement Summary:**
                        - **Original:** {uploaded_file.name}
                        - **Slides Transformed:** {num_enhanced}
                        - **Design:** Premium (Reference Quality)
                        - **Colors:** Professional Palette 🎨
                        - **Layout:** Icon Cards ✨
                        """)
                    
                    with col2:
                        # Download button
                        with open(saved_path, 'rb') as f:
                            st.download_button(
                                label="📥 Download PREMIUM PPT",
                                data=f,
                                file_name=Path(saved_path).name,
                                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                                use_container_width=True,
                                type="primary"
                            )
                        
                        if st.button("📂 Open File Location", use_container_width=True):
                            os.startfile(Path(saved_path).parent)
                    
                    st.markdown('</div>', unsafe_allow_html=True)
                
                else:
                    # Use standard PPTUpdater
                    client = GeminiClient(st.session_state.api_key)
                    updater = PPTUpdater(gemini_client=client, emoji_manager=st.session_state.emoji_manager)
                    
                    # Load presentation
                    status_text.text("📂 Loading presentation...")
                    progress_bar.progress(20)
                    presentation_info = updater.load_presentation(st.session_state.uploaded_file)
                    
                    emoji_map = {'None': 0, 'Minimal': 1, 'Moderate': 2, 'Abundant': 3}
                    emoji_level = emoji_map.get(emoji_intensity, 2)
                    
                    stats = {
                        'titles_enhanced': 0,
                        'bullets_enhanced': 0,
                        'notes_added': 0,
                        'visuals_optimized': 0
                    }
                    
                    # Add emojis
                    if add_emojis:
                        status_text.text("😊 Adding smart emojis...")
                        progress_bar.progress(35)
                        stats['titles_enhanced'] = updater.enhance_titles_with_emojis(emoji_level)
                    
                    # Enhance bullet points
                    if improve_content:
                        status_text.text("📝 Enhancing bullet points...")
                        progress_bar.progress(50)
                        stats['bullets_enhanced'] = updater.enhance_bullet_points()
                    
                    # Add speaker notes
                    if add_notes:
                        status_text.text("📄 Generating speaker notes...")
                        progress_bar.progress(65)
                        stats['notes_added'] = updater.add_speaker_notes()
                    
                    # Optimize visuals
                    if improve_design:
                        status_text.text("🎨 Optimizing visual design...")
                        progress_bar.progress(80)
                        stats['visuals_optimized'] = updater.optimize_visual_design()
                    
                    # Save
                    status_text.text("💾 Saving enhanced presentation...")
                    progress_bar.progress(90)
                    
                    output_path = output_dir / f"{original_name}_enhanced.pptx"
                    saved_path = updater.save(str(output_path))
                    
                    progress_bar.progress(100)
                    status_text.text("✅ Complete!")
                    
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Success
                    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
                    st.success("🎉 Your presentation has been enhanced!")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown(f"""
                        **📊 Enhancement Summary:**
                        - **Original:** {uploaded_file.name}
                        - **Total Slides:** {presentation_info.slide_count}
                        - **Titles Enhanced:** {stats['titles_enhanced']}
                        - **Notes Added:** {stats['notes_added']}
                        - **Visuals Optimized:** {stats['visuals_optimized']}
                        """)
                    
                    with col2:
                        # Download button
                        with open(saved_path, 'rb') as f:
                            st.download_button(
                                label="📥 Download Enhanced PPT",
                                data=f,
                                file_name=Path(saved_path).name,
                                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                                use_container_width=True,
                                type="primary"
                            )
                        
                        if st.button("📂 Open File Location", use_container_width=True):
                            os.startfile(Path(saved_path).parent)
                    
                    st.markdown('</div>', unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.exception(e)
