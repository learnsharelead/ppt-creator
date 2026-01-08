"""
Import & Convert Page - Convert documents and URLs to presentations
"""
import streamlit as st
from pathlib import Path
import tempfile
import os

def show_import_page():
    """Import and convert documents page"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("## 📥 Import & Convert")
    st.markdown("Transform documents, URLs, and existing content into presentations")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Import options tabs
    tab1, tab2, tab3 = st.tabs(["📄 Document", "🌐 URL", "📋 Paste Text"])
    
    with tab1:
        show_document_import()
    
    with tab2:
        show_url_import()
    
    with tab3:
        show_text_import()


def show_document_import():
    """Document import section"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 📄 Import Document")
    st.markdown("Upload PDF, Word, or text files")
    
    uploaded_file = st.file_uploader(
        "Choose a file",
        type=['pdf', 'docx', 'doc', 'txt', 'md'],
        help="Supported formats: PDF, Word (.docx), Text (.txt), Markdown (.md)"
    )
    
    if uploaded_file:
        st.success(f"✅ Uploaded: {uploaded_file.name}")
        
        col1, col2 = st.columns(2)
        
        with col1:
            num_slides = st.slider("Number of slides", 5, 25, 10)
            style = st.selectbox(
                "Presentation Style",
                ["Professional", "Creative", "Academic", "Business", "Tech"]
            )
        
        with col2:
            include_images = st.checkbox("Generate AI images", value=False)
            include_notes = st.checkbox("Generate speaker notes", value=True)
        
        if st.button("🚀 Convert to Presentation", type="primary", use_container_width=True):
            with st.spinner("Converting document..."):
                try:
                    from core.document_converter import DocumentConverter
                    
                    # Save uploaded file temporarily
                    with tempfile.NamedTemporaryFile(delete=False, suffix=Path(uploaded_file.name).suffix) as tmp:
                        tmp.write(uploaded_file.getvalue())
                        tmp_path = tmp.name
                    
                    # Convert
                    converter = DocumentConverter(st.session_state.api_key)
                    result = converter.convert_file(tmp_path, num_slides, style.lower())
                    
                    # Clean up temp file
                    os.unlink(tmp_path)
                    
                    if result:
                        st.session_state.converted_content = result
                        st.success("✅ Document converted successfully!")
                        
                        # Show preview
                        st.markdown("### 📋 Preview")
                        st.markdown(f"**Title:** {result.get('title', 'Untitled')}")
                        st.markdown(f"**Subtitle:** {result.get('subtitle', '')}")
                        st.markdown(f"**Slides:** {len(result.get('slides', []))}")
                        
                        with st.expander("View Slides"):
                            for idx, slide in enumerate(result.get('slides', [])):
                                st.markdown(f"**Slide {idx+1}: {slide.get('title', '')}**")
                                for point in slide.get('content', []):
                                    st.markdown(f"- {point}")
                                st.markdown("---")
                        
                        if st.button("✨ Generate Presentation", key="gen_from_doc"):
                            st.session_state.imported_structure = result
                            st.session_state.current_page = 'create'
                            st.rerun()
                    else:
                        st.error("❌ Failed to convert document")
                        
                except ImportError as e:
                    st.error(f"❌ Missing dependency: {e}")
                    st.info("Install required packages: pip install pymupdf python-docx")
                except Exception as e:
                    st.error(f"❌ Error: {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)


def show_url_import():
    """URL import section"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🌐 Import from URL")
    st.markdown("Convert any webpage into a presentation")
    
    url = st.text_input(
        "Enter URL",
        placeholder="https://example.com/article"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        num_slides = st.slider("Number of slides", 5, 20, 8, key="url_slides")
        style = st.selectbox(
            "Presentation Style",
            ["Professional", "Creative", "Academic", "Business"],
            key="url_style"
        )
    
    with col2:
        extract_images = st.checkbox("Extract images from page", value=False)
        summarize_content = st.checkbox("AI summarization", value=True)
    
    if url and st.button("🔗 Convert URL", type="primary", use_container_width=True):
        with st.spinner("Fetching and converting..."):
            try:
                from core.document_converter import URLToPresentation
                
                converter = URLToPresentation(st.session_state.api_key)
                result = converter.convert_url_to_presentation(url, num_slides, style.lower())
                
                if result:
                    st.session_state.converted_content = result
                    st.success("✅ URL converted successfully!")
                    
                    st.markdown("### 📋 Preview")
                    st.markdown(f"**Title:** {result.get('title', 'Web Content')}")
                    
                    with st.expander("View Slides"):
                        for idx, slide in enumerate(result.get('slides', [])):
                            st.markdown(f"**Slide {idx+1}: {slide.get('title', '')}**")
                            for point in slide.get('content', []):
                                st.markdown(f"- {point}")
                            st.markdown("---")
                    
                    if st.button("✨ Generate Presentation", key="gen_from_url"):
                        st.session_state.imported_structure = result
                        st.session_state.current_page = 'create'
                        st.rerun()
                else:
                    st.error("❌ Failed to convert URL")
                    
            except ImportError as e:
                st.error(f"❌ Missing dependency: {e}")
                st.info("Install required packages: pip install requests beautifulsoup4")
            except Exception as e:
                st.error(f"❌ Error: {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)


def show_text_import():
    """Text paste import section"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 📋 Paste Content")
    st.markdown("Paste text, notes, or outline to convert")
    
    text_content = st.text_area(
        "Paste your content here",
        height=300,
        placeholder="""Paste your content here. You can use:

# Headings for slide titles
- Bullet points for content
- Regular paragraphs

The AI will structure it into a presentation."""
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        num_slides = st.slider("Target slides", 5, 20, 10, key="text_slides")
        style = st.selectbox(
            "Style",
            ["Professional", "Creative", "Academic", "Business"],
            key="text_style"
        )
    
    with col2:
        content_type = st.selectbox(
            "Content Type",
            ["Auto-detect", "Outline", "Notes", "Article", "Bullet Points"]
        )
        generate_notes = st.checkbox("Generate speaker notes", value=True)
    
    if text_content and st.button("🔄 Convert to Presentation", type="primary", use_container_width=True):
        with st.spinner("Converting text..."):
            try:
                from core.gemini_client import GeminiClient
                
                client = GeminiClient(st.session_state.api_key)
                
                prompt = f"""Convert this text into a {num_slides}-slide {style.lower()} presentation.

Content type: {content_type}
Text:
{text_content[:5000]}

Return as JSON:
{{
    "title": "...",
    "subtitle": "...",
    "slides": [
        {{"title": "...", "content": ["..."], "speaker_notes": "...", "slide_type": "content"}}
    ]
}}"""
                
                response = client.generate_content(prompt)
                
                import re
                import json
                json_match = re.search(r'\{[\s\S]*\}', response)
                
                if json_match:
                    result = json.loads(json_match.group())
                    st.session_state.converted_content = result
                    st.success("✅ Text converted successfully!")
                    
                    st.markdown("### 📋 Preview")
                    st.markdown(f"**Title:** {result.get('title', '')}")
                    
                    with st.expander("View Slides"):
                        for idx, slide in enumerate(result.get('slides', [])):
                            st.markdown(f"**Slide {idx+1}: {slide.get('title', '')}**")
                            for point in slide.get('content', []):
                                st.markdown(f"- {point}")
                            st.markdown("---")
                    
                    if st.button("✨ Generate Presentation", key="gen_from_text"):
                        st.session_state.imported_structure = result
                        st.session_state.current_page = 'create'
                        st.rerun()
                else:
                    st.error("❌ Failed to parse response")
                    
            except Exception as e:
                st.error(f"❌ Error: {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)
