"""
Research Assistant Page
"""
import streamlit as st
from core.research_assistant import ResearchAssistant
from core.gemini_client import GeminiClient
import time

def show_research_page():
    """Research assistant page"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("## 🔍 AI Research Assistant")
    st.markdown("Get latest facts, statistics, and insights for your topic")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Check API key
    if not st.session_state.api_key:
        st.error("🔑 Please set your API key in Settings first!")
        if st.button("Go to Settings"):
            st.session_state.current_page = 'settings'
            st.rerun()
        return
    
    # Research form
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 📝 Research Topic")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        topic = st.text_input(
            "What would you like to research?",
            placeholder="e.g., Artificial Intelligence trends 2024, Climate change statistics...",
            help="Enter any topic to get comprehensive research"
        )
    
    with col2:
        depth = st.selectbox(
            "Research Depth",
            ["Light", "Moderate", "Deep"],
            index=1
        )
    
    # Research options
    with st.expander("🔧 Research Options"):
        col1, col2 = st.columns(2)
        
        with col1:
            include_stats = st.checkbox("Include Statistics", value=True)
            include_trends = st.checkbox("Include Trends", value=True)
            include_quotes = st.checkbox("Include Expert Quotes", value=False)
        
        with col2:
            include_examples = st.checkbox("Include Examples", value=True)
            include_sources = st.checkbox("Include Sources", value=True)
            recent_only = st.checkbox("Recent Data Only (2023+)", value=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Research button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        research_btn = st.button(
            "🔍 Start Research",
            use_container_width=True,
            type="primary",
            disabled=not topic
        )
    
    # Research process
    if research_btn and topic:
        st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
        st.markdown("### 🔄 Researching...")
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            # Initialize
            status_text.text("🔄 Initializing research...")
            progress_bar.progress(10)
            time.sleep(0.5)
            
            client = GeminiClient(st.session_state.api_key)
            researcher = ResearchAssistant(client)
            
            # Conduct research
            status_text.text("🔍 Gathering information...")
            progress_bar.progress(30)
            
            research_params = {
                'topic': topic,
                'depth': depth.lower(),
                'include_stats': include_stats,
                'include_trends': include_trends,
                'include_quotes': include_quotes,
                'include_examples': include_examples,
                'recent_only': recent_only
            }
            
            results = researcher.research_topic(**research_params)
            
            progress_bar.progress(70)
            status_text.text("📊 Analyzing data...")
            time.sleep(0.5)
            
            progress_bar.progress(100)
            status_text.text("✅ Research complete!")
            
            st.session_state.research_results = results
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Display results
            st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
            st.markdown("### 📊 Research Results")
            
            # Summary
            st.markdown("#### 📝 Summary")
            st.markdown(results.get('summary', 'No summary available'))
            
            # Key findings
            if 'key_findings' in results:
                st.markdown("#### 🔑 Key Findings")
                for finding in results['key_findings']:
                    st.markdown(f"- {finding}")
            
            # Statistics
            if include_stats and 'statistics' in results:
                st.markdown("#### 📈 Statistics")
                for stat in results['statistics']:
                    st.markdown(f"- {stat}")
            
            # Trends
            if include_trends and 'trends' in results:
                st.markdown("#### 📊 Trends")
                for trend in results['trends']:
                    st.markdown(f"- {trend}")
            
            # Examples
            if include_examples and 'examples' in results:
                st.markdown("#### 💡 Examples")
                for example in results['examples']:
                    st.markdown(f"- {example}")
            
            # Sources
            if include_sources and 'sources' in results:
                st.markdown("#### 🔗 Sources")
                for source in results['sources']:
                    st.markdown(f"- {source}")
            
            # Actions
            st.markdown("<br>", unsafe_allow_html=True)
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("📥 Export as PDF", use_container_width=True):
                    st.info("PDF export coming soon!")
            
            with col2:
                if st.button("📋 Copy to Clipboard", use_container_width=True):
                    st.success("✅ Use Ctrl+C to copy the results above")
            
            with col3:
                if st.button("🚀 Use in Presentation", use_container_width=True, type="primary"):
                    st.session_state.current_page = 'create'
                    st.session_state.research_data = results
                    st.rerun()
            
            st.markdown('</div>', unsafe_allow_html=True)
            
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.exception(e)
    
    # Research history
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 📜 Recent Research")
    
    # Placeholder for research history
    st.info("Your recent research topics will appear here")
    
    st.markdown('</div>', unsafe_allow_html=True)
