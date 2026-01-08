"""
Audio & Narration Page - Generate voice narration for presentations
"""
import streamlit as st
from pathlib import Path


def show_audio_page():
    """Audio and narration generation page"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("## 🎤 Audio & Narration")
    st.markdown("Generate AI voice narration for your presentations")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Check for presentation data
    has_presentation = 'generated_structure' in st.session_state and st.session_state.generated_structure
    
    if not has_presentation:
        st.warning("⚠️ No presentation loaded. Generate or import a presentation first.")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✨ Create New Presentation", use_container_width=True):
                st.session_state.current_page = 'create'
                st.rerun()
        with col2:
            if st.button("📥 Import Document", use_container_width=True):
                st.session_state.current_page = 'import'
                st.rerun()
        return
    
    presentation = st.session_state.generated_structure
    
    # Voice settings
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🎙️ Voice Settings")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        voice_style = st.selectbox(
            "Voice Style",
            [
                "Professional Male",
                "Professional Female", 
                "Friendly Male",
                "Friendly Female",
                "News Anchor",
                "Educator"
            ]
        )
    
    with col2:
        language = st.selectbox(
            "Language",
            [
                "English (US)",
                "English (UK)",
                "Spanish",
                "French",
                "German",
                "Italian",
                "Portuguese",
                "Hindi",
                "Chinese",
                "Japanese"
            ]
        )
    
    with col3:
        speed = st.slider("Speaking Speed", 0.5, 2.0, 1.0, 0.1)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Narration preview
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 📝 Narration Scripts")
    
    slides = presentation.get('slides', [])
    
    # Generate/Edit scripts
    if 'narration_scripts' not in st.session_state:
        st.session_state.narration_scripts = {}
    
    for idx, slide in enumerate(slides):
        slide_title = slide.get('title', f'Slide {idx + 1}')
        content = slide.get('content', [])
        notes = slide.get('speaker_notes', '')
        
        with st.expander(f"📄 Slide {idx + 1}: {slide_title}"):
            # Show slide content
            st.markdown("**Slide Content:**")
            for point in content:
                st.markdown(f"- {point}")
            
            st.markdown("---")
            
            # Narration script
            default_script = st.session_state.narration_scripts.get(
                idx,
                notes if notes else f"Now let's discuss {slide_title}. " + " ".join(content[:3])
            )
            
            script = st.text_area(
                "Narration Script",
                value=default_script,
                height=100,
                key=f"script_{idx}"
            )
            
            st.session_state.narration_scripts[idx] = script
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("🤖 AI Improve", key=f"improve_{idx}"):
                    with st.spinner("Improving script..."):
                        try:
                            from core.narration_generator import NarrationGenerator
                            
                            gen = NarrationGenerator(st.session_state.api_key)
                            improved = gen.generate_narration_script(
                                slide_title, content, notes, 'professional', 30
                            )
                            st.session_state.narration_scripts[idx] = improved
                            st.rerun()
                        except Exception as e:
                            st.error(f"Error: {e}")
            
            with col2:
                word_count = len(script.split())
                duration = (word_count / 150) * 60
                st.caption(f"~{duration:.0f} seconds ({word_count} words)")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Generation options
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🎵 Generate Audio")
    
    col1, col2 = st.columns(2)
    
    with col1:
        tts_engine = st.radio(
            "TTS Engine",
            ["Google TTS (Online)", "System TTS (Offline)"],
            help="Google TTS requires internet, System TTS works offline"
        )
    
    with col2:
        output_format = st.selectbox(
            "Output Format",
            ["MP3 (per slide)", "Single MP3", "WAV"]
        )
        
        include_timing = st.checkbox("Generate timing file", value=True)
    
    if st.button("🎤 Generate All Audio", type="primary", use_container_width=True):
        with st.spinner("Generating audio narration..."):
            try:
                from core.narration_generator import NarrationGenerator
                
                gen = NarrationGenerator(st.session_state.api_key)
                
                # Prepare presentation data with scripts
                pres_data = presentation.copy()
                for idx, slide in enumerate(pres_data.get('slides', [])):
                    slide['speaker_notes'] = st.session_state.narration_scripts.get(idx, '')
                
                # Generate audio
                engine = 'gtts' if 'Google' in tts_engine else 'pyttsx3'
                lang_code = language.split()[0].lower()[:2]
                
                result = gen.generate_presentation_audio(
                    pres_data,
                    voice_style=voice_style.lower().replace(' ', '_'),
                    tts_engine=engine,
                    language=lang_code
                )
                
                if result:
                    st.session_state.narration_result = result
                    st.success(f"✅ Generated {len(result.segments)} audio files!")
                    st.info(f"Total duration: {result.total_duration / 60:.1f} minutes")
                    
                    # Show download links
                    for segment in result.segments:
                        if segment.audio_path and Path(segment.audio_path).exists():
                            with open(segment.audio_path, 'rb') as f:
                                st.download_button(
                                    f"📥 Slide {segment.slide_index + 1}",
                                    f.read(),
                                    file_name=Path(segment.audio_path).name,
                                    mime="audio/mp3",
                                    key=f"download_{segment.slide_index}"
                                )
                else:
                    st.error("❌ Failed to generate audio")
                    
            except ImportError as e:
                st.error(f"❌ Missing dependency: {e}")
                st.info("Install: pip install gtts pyttsx3")
            except Exception as e:
                st.error(f"❌ Error: {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Export options
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 📤 Export")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📄 Export Scripts", use_container_width=True):
            # Create script text
            script_text = "# Narration Scripts\n\n"
            for idx, script in st.session_state.narration_scripts.items():
                script_text += f"## Slide {idx + 1}\n{script}\n\n"
            
            st.download_button(
                "📥 Download Scripts",
                script_text,
                file_name="narration_scripts.md",
                mime="text/markdown"
            )
    
    with col2:
        if st.button("⏱️ Export Timing", use_container_width=True):
            if 'narration_result' in st.session_state:
                import json
                timing_data = []
                current_time = 0
                for segment in st.session_state.narration_result.segments:
                    timing_data.append({
                        'slide': segment.slide_index + 1,
                        'start': current_time,
                        'duration': segment.duration_seconds
                    })
                    current_time += segment.duration_seconds
                
                st.download_button(
                    "📥 Download Timing",
                    json.dumps(timing_data, indent=2),
                    file_name="timing.json",
                    mime="application/json"
                )
            else:
                st.info("Generate audio first to export timing")
    
    with col3:
        if st.button("🎬 Export as Video", use_container_width=True):
            st.info("🚧 Video export coming soon!")
    
    st.markdown('</div>', unsafe_allow_html=True)
