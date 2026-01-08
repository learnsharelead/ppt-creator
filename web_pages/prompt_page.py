"""
Prompt Studio Page
"""
import streamlit as st
from core.prompt_engine import PromptEngine

def show_prompt_page():
    """Prompt engineering studio page"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("## 🎯 Prompt Studio")
    st.markdown("Craft the perfect prompt for your presentation")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Template selection
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 📋 Choose a Template")
    
    templates = st.session_state.prompt_engine.get_templates()
    
    col1, col2, col3 = st.columns(3)
    
    template_names = list(templates.keys())
    for idx, template_name in enumerate(template_names):
        col = [col1, col2, col3][idx % 3]
        with col:
            if st.button(f"📄 {template_name}", key=f"template_{idx}", use_container_width=True):
                st.session_state.selected_template = template_name
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Prompt builder
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### ✍️ Build Your Prompt")
    
    selected_template = st.session_state.get('selected_template', 'Business Presentation')
    
    if selected_template in templates:
        template = templates[selected_template]
        
        st.markdown(f"**Template:** {selected_template}")
        st.markdown(f"*{template.get('description', '')}*")
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Prompt sections
        sections = template.get('sections', {})
        variables = template.get('variables', [])
        
        prompt_parts = {}
        
        if sections:
            for section_name, section_info in sections.items():
                prompt_parts[section_name] = st.text_area(
                    section_info.get('label', section_name),
                    value=section_info.get('default', ''),
                    help=section_info.get('help', ''),
                    height=100
                )
        elif variables:
            col1, col2 = st.columns(2)
            for idx, var in enumerate(variables):
                label = var.replace('_', ' ').title()
                
                # Determine widget type
                if var == 'num_slides':
                    # Use first column for number input always? Or just flow
                    prompt_parts[var] = st.number_input(label, min_value=5, max_value=50, value=12)
                elif var == 'topic':
                    prompt_parts[var] = st.text_area(label, placeholder="Enter the main topic of presentation...", height=100)
                else:
                    # Alternating columns for other fields
                    use_col = col1 if idx % 2 == 0 else col2
                    with use_col:
                        prompt_parts[var] = st.text_input(label)
    else:
        # Custom prompt
        st.markdown("**Custom Prompt**")
        prompt_parts = {
            'topic': st.text_input("Topic", placeholder="What is your presentation about?"),
            'audience': st.text_input("Target Audience", placeholder="Who is this for?"),
            'goal': st.text_area("Goal", placeholder="What do you want to achieve?", height=100),
            'key_points': st.text_area("Key Points", placeholder="Main points to cover (one per line)", height=150)
        }
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Build prompt
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🔧 Generated Prompt")
    
    if st.button("🚀 Build Prompt", use_container_width=True, type="primary"):
        # Combine all parts
        full_prompt = st.session_state.prompt_engine.build_prompt(
            template_name=selected_template,
            **prompt_parts
        )
        
        st.session_state.built_prompt = full_prompt
    
    if 'built_prompt' in st.session_state:
        st.text_area(
            "Your Enhanced Prompt",
            value=st.session_state.built_prompt,
            height=300,
            help="Copy this prompt or use it directly to generate a presentation"
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📋 Copy to Clipboard", use_container_width=True):
                st.success("✅ Copied! (Use Ctrl+C to copy the text above)")
        
        with col2:
            if st.button("🚀 Generate Presentation", use_container_width=True, type="primary"):
                st.session_state.current_page = 'create'
                st.session_state.prompt_topic = st.session_state.built_prompt
                st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Tips
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 💡 Prompt Engineering Tips")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **✅ Do:**
        - Be specific about your topic
        - Define your target audience
        - Mention key points to cover
        - Specify the desired tone
        - Include any constraints (time, slides)
        """)
    
    with col2:
        st.markdown("""
        **❌ Don't:**
        - Be too vague or general
        - Forget to mention the purpose
        - Ignore your audience
        - Overload with too many topics
        - Use unclear language
        """)
    
    st.markdown('</div>', unsafe_allow_html=True)
