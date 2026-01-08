"""
Templates Library Page
"""
import streamlit as st
from core.database import DatabaseManager

def show_templates_page():
    """Templates library page"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("## 📚 Templates Library")
    st.markdown("Browse and use professional presentation templates")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Template categories
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🗂️ Categories")
    
    categories = [
        "All Templates",
        "Business",
        "Technology",
        "Education",
        "Marketing",
        "Sales",
        "Creative"
    ]
    
    cols = st.columns(len(categories))
    selected_category = "All Templates"
    
    for idx, category in enumerate(categories):
        with cols[idx]:
            if st.button(category, key=f"cat_{idx}", use_container_width=True):
                selected_category = category
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Templates grid
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown(f"### 📄 {selected_category}")
    
    # Get templates from database
    db = st.session_state.db
    try:
        templates = db.get_templates()
    except:
        templates = []
    
    if not templates:
        # Show default templates
        default_templates = [
            {
                'name': 'Corporate Pitch',
                'category': 'Business',
                'description': 'Professional business pitch deck',
                'slides': 12,
                'style': 'Professional',
                'color': 'Corporate Blue'
            },
            {
                'name': 'Product Launch',
                'category': 'Marketing',
                'description': 'Exciting product launch presentation',
                'slides': 15,
                'style': 'Creative',
                'color': 'Vibrant'
            },
            {
                'name': 'Tech Startup',
                'category': 'Technology',
                'description': 'Modern tech startup deck',
                'slides': 10,
                'style': 'Tech',
                'color': 'Innovation Purple'
            },
            {
                'name': 'Sales Report',
                'category': 'Sales',
                'description': 'Quarterly sales performance',
                'slides': 8,
                'style': 'Business',
                'color': 'Success Green'
            },
            {
                'name': 'Educational Course',
                'category': 'Education',
                'description': 'Academic course presentation',
                'slides': 20,
                'style': 'Academic',
                'color': 'Executive Gray'
            },
            {
                'name': 'Creative Portfolio',
                'category': 'Creative',
                'description': 'Showcase your creative work',
                'slides': 16,
                'style': 'Vibrant',
                'color': 'Energy Orange'
            }
        ]
        templates = default_templates
    
    # Filter by category
    if selected_category != "All Templates":
        templates = [t for t in templates if t.get('category') == selected_category]
    
    # PREVIEW SECTION - Show at top of page (more visible)
    if 'preview_template' in st.session_state and st.session_state.preview_template:
        pt = st.session_state.preview_template
        
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 16px;
            padding: 2rem;
            margin-bottom: 2rem;
            box-shadow: 0 10px 40px rgba(102, 126, 234, 0.3);
        ">
            <h2 style="color: white; margin-top: 0;">👁️ Template Preview</h2>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.markdown(f"### {pt['name']}")
            st.markdown(f"**Category:** {pt.get('category', 'General')}")
            st.markdown(f"**Description:** {pt.get('description', '')}")
            st.markdown("---")
            st.markdown(f"📊 **Slides:** {pt.get('slides', 10)}")
            st.markdown(f"🎨 **Style:** {pt.get('style', 'Professional')}")
            st.markdown(f"🌈 **Color:** {pt.get('color', 'Default')}")
        
        with col2:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
                padding: 30px;
                border-radius: 12px;
                height: 250px;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-direction: column;
                text-align: center;
                color: white;
            ">
                <div style="font-size: 60px; margin-bottom: 15px;">🎨</div>
                <h3 style="margin: 0;">Template Styles</h3>
                <p style="opacity: 0.8;">""" + pt.get('style', 'Professional') + """ Design</p>
                <p style="opacity: 0.6; font-size: 0.9rem;">Color: """ + pt.get('color', 'Default') + """</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 1, 2])
        
        with col1:
            if st.button("✨ Use This Template", key="use_preview_main", type="primary", use_container_width=True):
                st.session_state.current_page = 'create'
                st.session_state.template_data = pt
                st.session_state.preview_template = None
                st.rerun()
        
        with col2:
            if st.button("❌ Close Preview", key="close_preview_main", use_container_width=True):
                st.session_state.preview_template = None
                st.rerun()
        
        st.markdown("---")
                
    st.markdown("---")
    
    # Display templates in grid
    cols = st.columns(3)
    
    for idx, template in enumerate(templates):
        col = cols[idx % 3]
        
        with col:
            with st.container():
                st.markdown(f"""
                <div style="
                    background: var(--card-bg);
                    border: 1px solid var(--border-color);
                    border-radius: 12px;
                    padding: 1.5rem;
                    margin-bottom: 1rem;
                    transition: all 0.3s ease;
                ">
                    <h3 style="margin-top: 0;">{template['name']}</h3>
                    <p style="color: var(--text-secondary); font-size: 0.9rem;">
                        {template['description']}
                    </p>
                    <div style="margin: 1rem 0;">
                        <span style="background: var(--glass-bg); padding: 0.25rem 0.75rem; border-radius: 6px; font-size: 0.85rem; margin-right: 0.5rem;">
                            📊 {template['slides']} slides
                        </span>
                        <span style="background: var(--glass-bg); padding: 0.25rem 0.75rem; border-radius: 6px; font-size: 0.85rem;">
                            🎨 {template['style']}
                        </span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                col1, col2 = st.columns(2)
                
                with col1:
                    if st.button("👁️ Preview", key=f"preview_{idx}", use_container_width=True):
                        st.session_state.preview_template = template
                        st.rerun()
                
                with col2:
                    if st.button("✨ Use", key=f"use_{idx}", use_container_width=True, type="primary"):
                        st.session_state.current_page = 'create'
                        st.session_state.template_data = template
                        st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Create custom template
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### ➕ Create Custom Template")
    
    with st.expander("Create New Template"):
        col1, col2 = st.columns(2)
        
        with col1:
            template_name = st.text_input("Template Name")
            category = st.selectbox("Category", categories[1:])  # Exclude "All Templates"
            description = st.text_area("Description")
        
        with col2:
            num_slides = st.number_input("Number of Slides", min_value=5, max_value=30, value=10)
            style = st.selectbox("Style", ["Professional", "Creative", "Academic", "Business", "Minimalist", "Tech", "Vibrant"])
            color_scheme = st.selectbox("Color Scheme", ["Corporate Blue", "Executive Gray", "Success Green", "Innovation Purple", "Energy Orange", "Tech Dark"])
        
        if st.button("💾 Save Template", use_container_width=True, type="primary"):
            template_data = {
                'name': template_name,
                'category': category,
                'description': description,
                'slides': num_slides,
                'style': style,
                'color': color_scheme
            }
            
            db.save_template(
                name=template_name,
                style=style.lower(),
                content=template_data,
                color_scheme=color_scheme.lower().replace(' ', '_'),
                emoji_intensity=2
            )
            
            st.success(f"✅ Template '{template_name}' saved!")
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
