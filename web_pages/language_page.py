"""
Multi-Language Page - Generate and translate presentations in multiple languages
"""
import streamlit as st


def show_language_page():
    """Multi-language support page"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("## 🌐 Multi-Language")
    st.markdown("Create presentations in 35+ languages")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Tabs for different modes
    tab1, tab2, tab3 = st.tabs(["🆕 Create in Language", "🔄 Translate Existing", "🌍 Language Tools"])
    
    with tab1:
        show_create_in_language()
    
    with tab2:
        show_translate_presentation()
    
    with tab3:
        show_language_tools()


def show_create_in_language():
    """Create presentation directly in a language"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🆕 Create in Any Language")
    st.markdown("Generate a presentation directly in your target language")
    
    from core.language_manager import LanguageManager
    lang_manager = LanguageManager(st.session_state.get('api_key'))
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Language selection with search
        languages = lang_manager.get_language_names()
        target_language = st.selectbox(
            "Select Language",
            languages,
            index=0
        )
        
        topic = st.text_input(
            "Presentation Topic",
            placeholder="Enter topic in English or target language"
        )
    
    with col2:
        num_slides = st.slider("Number of Slides", 5, 25, 10)
        style = st.selectbox(
            "Presentation Style",
            ["Professional", "Creative", "Academic", "Business", "Tech"]
        )
    
    # Additional options
    col1, col2 = st.columns(2)
    
    with col1:
        include_notes = st.checkbox("Generate speaker notes", value=True)
        use_native_fonts = st.checkbox("Use native fonts", value=True)
    
    with col2:
        rtl_support = st.checkbox(
            "Right-to-left support", 
            value=lang_manager.is_rtl(lang_manager.get_language_code(target_language))
        )
        include_english = st.checkbox("Include English subtitles", value=False)
    
    if topic and st.button("🚀 Generate Presentation", type="primary", use_container_width=True):
        with st.spinner(f"Generating presentation in {target_language}..."):
            try:
                lang_code = lang_manager.get_language_code(target_language)
                result = lang_manager.generate_presentation_in_language(
                    topic, lang_code, style.lower(), num_slides
                )
                
                if result:
                    st.session_state.generated_structure = result
                    st.success(f"✅ Presentation generated in {target_language}!")
                    
                    # Preview
                    st.markdown("### 📋 Preview")
                    st.markdown(f"**Title:** {result.get('title', '')}")
                    st.markdown(f"**Subtitle:** {result.get('subtitle', '')}")
                    
                    with st.expander("View Slides"):
                        for idx, slide in enumerate(result.get('slides', [])):
                            st.markdown(f"**Slide {idx+1}: {slide.get('title', '')}**")
                            for point in slide.get('content', []):
                                st.markdown(f"- {point}")
                            st.markdown("---")
                    
                    if st.button("✨ Create PowerPoint", key="create_ppt_lang"):
                        st.session_state.current_page = 'create'
                        st.rerun()
                else:
                    st.error("❌ Failed to generate presentation")
                    
            except Exception as e:
                st.error(f"❌ Error: {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)


def show_translate_presentation():
    """Translate existing presentation"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🔄 Translate Presentation")
    st.markdown("Translate an existing presentation to another language")
    
    # Check for existing presentation
    has_presentation = 'generated_structure' in st.session_state and st.session_state.generated_structure
    
    if not has_presentation:
        st.warning("⚠️ No presentation loaded. Create or import a presentation first.")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✨ Create Presentation", use_container_width=True):
                st.session_state.current_page = 'create'
                st.rerun()
        with col2:
            if st.button("📥 Import Document", use_container_width=True):
                st.session_state.current_page = 'import'
                st.rerun()
        return
    
    presentation = st.session_state.generated_structure
    
    from core.language_manager import LanguageManager
    lang_manager = LanguageManager(st.session_state.get('api_key'))
    
    st.markdown("**Current Presentation:**")
    st.markdown(f"Title: {presentation.get('title', 'Untitled')}")
    st.markdown(f"Slides: {len(presentation.get('slides', []))}")
    
    # Detect current language
    detected_lang = lang_manager.detect_language(presentation.get('title', ''))
    st.caption(f"Detected language: {lang_manager.SUPPORTED_LANGUAGES.get(detected_lang, {}).get('name', 'Unknown')}")
    
    st.markdown("---")
    
    # Target language selection
    col1, col2 = st.columns(2)
    
    with col1:
        languages = lang_manager.get_language_names()
        target_language = st.selectbox(
            "Translate to",
            languages,
            index=1  # Default to second language (Spanish)
        )
    
    with col2:
        preserve_formatting = st.checkbox("Preserve formatting", value=True)
        translate_notes = st.checkbox("Translate speaker notes", value=True)
    
    if st.button("🔄 Translate Presentation", type="primary", use_container_width=True):
        with st.spinner(f"Translating to {target_language}..."):
            try:
                lang_code = lang_manager.get_language_code(target_language)
                
                translated = lang_manager.translate_presentation_content(
                    presentation, lang_code
                )
                
                if translated:
                    st.session_state.translated_presentation = translated
                    st.success(f"✅ Translated to {target_language}!")
                    
                    # Show comparison
                    st.markdown("### 📋 Translation Preview")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**Original**")
                        st.markdown(f"Title: {presentation.get('title', '')}")
                    
                    with col2:
                        st.markdown("**Translated**")
                        st.markdown(f"Title: {translated.get('title', '')}")
                    
                    with st.expander("View All Translations"):
                        for idx, (orig, trans) in enumerate(zip(
                            presentation.get('slides', []),
                            translated.get('slides', [])
                        )):
                            st.markdown(f"**Slide {idx+1}**")
                            st.markdown(f"Original: {orig.get('title', '')}")
                            st.markdown(f"Translated: {trans.get('title', '')}")
                            st.markdown("---")
                    
                    if st.button("✨ Use Translated Version", key="use_translated"):
                        st.session_state.generated_structure = translated
                        st.session_state.current_page = 'create'
                        st.rerun()
                else:
                    st.error("❌ Translation failed")
                    
            except Exception as e:
                st.error(f"❌ Error: {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)


def show_language_tools():
    """Language utility tools"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🛠️ Language Tools")
    
    from core.language_manager import LanguageManager
    lang_manager = LanguageManager(st.session_state.get('api_key'))
    
    # Quick translate
    st.markdown("#### 📝 Quick Translate")
    
    col1, col2 = st.columns(2)
    
    with col1:
        source_text = st.text_area(
            "Text to translate",
            height=150,
            placeholder="Enter text here..."
        )
    
    with col2:
        languages = lang_manager.get_language_names()
        target = st.selectbox("Target Language", languages, key="quick_target")
        
        if source_text:
            detected = lang_manager.detect_language(source_text)
            st.caption(f"Detected: {lang_manager.SUPPORTED_LANGUAGES.get(detected, {}).get('name', 'Unknown')}")
    
    if source_text and st.button("🔄 Translate", use_container_width=True):
        with st.spinner("Translating..."):
            try:
                lang_code = lang_manager.get_language_code(target)
                result = lang_manager.translate_text(source_text, lang_code)
                
                st.markdown("**Translation:**")
                st.text_area("Result", value=result.translated_text, height=150)
                st.caption(f"Confidence: {result.confidence * 100:.0f}%")
                
            except Exception as e:
                st.error(f"Error: {e}")
    
    st.markdown("---")
    
    # Supported languages list
    st.markdown("#### 🌍 Supported Languages")
    
    languages = lang_manager.SUPPORTED_LANGUAGES
    
    # Display in grid
    cols = st.columns(4)
    for idx, (code, info) in enumerate(languages.items()):
        with cols[idx % 4]:
            rtl_badge = "🔄" if info['rtl'] else ""
            st.markdown(f"**{info['native']}** {rtl_badge}")
            st.caption(info['name'])
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Font recommendations
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("#### 🔤 Font Recommendations")
    
    selected_lang = st.selectbox(
        "Select language for font info",
        lang_manager.get_language_names(),
        key="font_lang"
    )
    
    if selected_lang:
        lang_code = lang_manager.get_language_code(selected_lang)
        fonts = lang_manager.get_font_recommendations(lang_code)
        
        st.markdown(f"**Recommended fonts for {selected_lang}:**")
        st.markdown(f"- Title font: `{fonts['title']}`")
        st.markdown(f"- Body font: `{fonts['body']}`")
        
        if lang_manager.is_rtl(lang_code):
            st.info("ℹ️ This language uses right-to-left text direction")
    
    st.markdown('</div>', unsafe_allow_html=True)
