"""
Charts and Infographics Page - Complete Implementation
"""
import streamlit as st
from core.infographic_engine import InfographicEngine
import matplotlib.pyplot as plt
import numpy as np
from io import BytesIO
from pathlib import Path


def show_charts_page():
    """Charts and infographics page"""
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("## 📊 Charts & Infographics")
    st.markdown("Create beautiful data visualizations for your presentations")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Chart type selection
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown("### 🎨 Select Chart Type")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    chart_types = {
        'Bar Chart': '📊',
        'Pie Chart': '🥧',
        'Line Chart': '📈',
        'Progress Bar': '⏳',
        'Timeline': '📅'
    }
    
    for idx, (chart_name, icon) in enumerate(chart_types.items()):
        col = [col1, col2, col3, col4, col5][idx]
        with col:
            if st.button(f"{icon}\n{chart_name}", key=f"chart_{idx}", use_container_width=True):
                st.session_state.selected_chart_type = chart_name
    
    if 'selected_chart_type' not in st.session_state:
        st.session_state.selected_chart_type = 'Bar Chart'
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Chart configuration
    chart_type = st.session_state.selected_chart_type
    
    st.markdown('<div class="glass-card fade-in">', unsafe_allow_html=True)
    st.markdown(f"### ⚙️ Configure {chart_type}")
    
    if chart_type == 'Bar Chart':
        show_bar_chart_config()
    elif chart_type == 'Pie Chart':
        show_pie_chart_config()
    elif chart_type == 'Line Chart':
        show_line_chart_config()
    elif chart_type == 'Progress Bar':
        show_progress_config()
    elif chart_type == 'Timeline':
        show_timeline_config()
    
    st.markdown('</div>', unsafe_allow_html=True)


def get_color_palette(scheme: str, n: int) -> list:
    """Get color palette based on scheme"""
    palettes = {
        'blue': ['#1e3a8a', '#2563eb', '#3b82f6', '#60a5fa', '#93c5fd', '#bfdbfe', '#dbeafe'],
        'green': ['#14532d', '#15803d', '#22c55e', '#4ade80', '#86efac', '#bbf7d0', '#dcfce7'],
        'purple': ['#581c87', '#7c3aed', '#8b5cf6', '#a78bfa', '#c4b5fd', '#ddd6fe', '#ede9fe'],
        'orange': ['#9a3412', '#ea580c', '#f97316', '#fb923c', '#fdba74', '#fed7aa', '#ffedd5'],
        'rainbow': ['#ef4444', '#f97316', '#eab308', '#22c55e', '#06b6d4', '#3b82f6', '#8b5cf6'],
        'pastel': ['#fda4af', '#fdba74', '#fde047', '#86efac', '#67e8f9', '#a5b4fc', '#d8b4fe'],
        'vibrant': ['#dc2626', '#ea580c', '#ca8a04', '#16a34a', '#0891b2', '#2563eb', '#7c3aed'],
        'corporate': ['#1e40af', '#1e3a8a', '#3b82f6', '#60a5fa', '#93c5fd', '#bfdbfe', '#dbeafe'],
    }
    colors = palettes.get(scheme.lower(), palettes['blue'])
    return (colors * ((n // len(colors)) + 1))[:n]


def show_bar_chart_config():
    """Bar chart configuration"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        title = st.text_input("Chart Title", value="Sales by Quarter")
        x_label = st.text_input("X-axis Label", value="Quarter")
        y_label = st.text_input("Y-axis Label", value="Sales ($)")
    
    with col2:
        color_scheme = st.selectbox(
            "Color Scheme",
            ["Blue", "Green", "Purple", "Orange", "Rainbow"]
        )
        orientation = st.radio("Orientation", ["Vertical", "Horizontal"])
    
    # Data input
    st.markdown("**📊 Data**")
    
    num_bars = st.number_input("Number of Bars", min_value=2, max_value=10, value=4)
    
    labels = []
    values = []
    
    for i in range(num_bars):
        col1, col2 = st.columns(2)
        with col1:
            label = st.text_input(f"Label {i+1}", value=f"Q{i+1}", key=f"bar_label_{i}")
            labels.append(label)
        with col2:
            value = st.number_input(f"Value {i+1}", value=100*(i+1), key=f"bar_value_{i}")
            values.append(value)
    
    if st.button("🎨 Generate Chart", use_container_width=True, type="primary"):
        # Create chart
        fig, ax = plt.subplots(figsize=(10, 6))
        colors = get_color_palette(color_scheme, len(labels))
        
        if orientation == "Vertical":
            bars = ax.bar(labels, values, color=colors, edgecolor='white', linewidth=1.5)
            ax.set_xlabel(x_label, fontsize=12)
            ax.set_ylabel(y_label, fontsize=12)
        else:
            bars = ax.barh(labels, values, color=colors, edgecolor='white', linewidth=1.5)
            ax.set_xlabel(y_label, fontsize=12)
            ax.set_ylabel(x_label, fontsize=12)
        
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        # Add value labels
        for bar, val in zip(bars, values):
            if orientation == "Vertical":
                ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(values)*0.02,
                       f'{val:,.0f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
            else:
                ax.text(bar.get_width() + max(values)*0.02, bar.get_y() + bar.get_height()/2,
                       f'{val:,.0f}', ha='left', va='center', fontsize=10, fontweight='bold')
        
        plt.tight_layout()
        st.pyplot(fig)
        
        # Download button
        buf = BytesIO()
        fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
        buf.seek(0)
        st.download_button("📥 Download Chart", buf, file_name="bar_chart.png", mime="image/png")


def show_pie_chart_config():
    """Pie chart configuration - FULLY IMPLEMENTED"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        title = st.text_input("Chart Title", value="Market Share", key="pie_title")
        show_percentages = st.checkbox("Show Percentages", value=True)
    
    with col2:
        color_scheme = st.selectbox(
            "Color Scheme",
            ["Pastel", "Vibrant", "Corporate", "Rainbow"],
            key="pie_colors"
        )
        explode_largest = st.checkbox("Explode Largest Slice", value=False)
    
    # Data input
    st.markdown("**📊 Data**")
    
    num_slices = st.number_input("Number of Slices", min_value=2, max_value=8, value=4, key="pie_slices")
    
    labels = []
    values = []
    
    for i in range(num_slices):
        col1, col2 = st.columns(2)
        with col1:
            label = st.text_input(f"Label {i+1}", value=f"Category {i+1}", key=f"pie_label_{i}")
            labels.append(label)
        with col2:
            value = st.number_input(f"Value {i+1}", value=25, key=f"pie_value_{i}")
            values.append(value)
    
    if st.button("🎨 Generate Pie Chart", use_container_width=True, type="primary"):
        fig, ax = plt.subplots(figsize=(10, 8))
        colors = get_color_palette(color_scheme, len(labels))
        
        # Explode largest slice if enabled
        explode = [0] * len(values)
        if explode_largest and values:
            max_idx = values.index(max(values))
            explode[max_idx] = 0.1
        
        # Create pie chart
        wedges, texts, autotexts = ax.pie(
            values, 
            labels=labels,
            colors=colors,
            explode=explode,
            autopct='%1.1f%%' if show_percentages else '',
            startangle=90,
            shadow=True,
            wedgeprops={'edgecolor': 'white', 'linewidth': 2}
        )
        
        # Style
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        
        for text in texts:
            text.set_fontsize(11)
        for autotext in autotexts:
            autotext.set_fontsize(10)
            autotext.set_fontweight('bold')
        
        plt.tight_layout()
        st.pyplot(fig)
        
        # Download button
        buf = BytesIO()
        fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
        buf.seek(0)
        st.download_button("📥 Download Chart", buf, file_name="pie_chart.png", mime="image/png")


def show_line_chart_config():
    """Line chart configuration - FULLY IMPLEMENTED"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        title = st.text_input("Chart Title", value="Growth Over Time", key="line_title")
        x_label = st.text_input("X-axis Label", value="Month", key="line_x")
        y_label = st.text_input("Y-axis Label", value="Revenue", key="line_y")
    
    with col2:
        line_style = st.selectbox("Line Style", ["Solid", "Dashed", "Dotted"], key="line_style")
        show_markers = st.checkbox("Show Markers", value=True)
        show_grid = st.checkbox("Show Grid", value=True)
        fill_area = st.checkbox("Fill Area Under Line", value=False)
    
    st.markdown("**📊 Data**")
    
    num_points = st.number_input("Number of Points", min_value=3, max_value=12, value=6, key="line_points")
    
    x_labels = []
    y_values = []
    
    default_months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    
    for i in range(num_points):
        col1, col2 = st.columns(2)
        with col1:
            label = st.text_input(f"Label {i+1}", value=default_months[i % 12], key=f"line_label_{i}")
            x_labels.append(label)
        with col2:
            value = st.number_input(f"Value {i+1}", value=100 + i*20 + np.random.randint(-10, 30), key=f"line_value_{i}")
            y_values.append(value)
    
    if st.button("🎨 Generate Line Chart", use_container_width=True, type="primary"):
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Line style mapping
        styles = {'Solid': '-', 'Dashed': '--', 'Dotted': ':'}
        
        # Plot line
        line, = ax.plot(
            x_labels, y_values,
            linestyle=styles.get(line_style, '-'),
            color='#3b82f6',
            linewidth=3,
            marker='o' if show_markers else None,
            markersize=10,
            markerfacecolor='white',
            markeredgecolor='#3b82f6',
            markeredgewidth=2
        )
        
        # Fill area if enabled
        if fill_area:
            ax.fill_between(x_labels, y_values, alpha=0.3, color='#3b82f6')
        
        # Styling
        ax.set_xlabel(x_label, fontsize=12)
        ax.set_ylabel(y_label, fontsize=12)
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        
        if show_grid:
            ax.grid(True, linestyle='--', alpha=0.7)
        
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        plt.tight_layout()
        st.pyplot(fig)
        
        # Download button
        buf = BytesIO()
        fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
        buf.seek(0)
        st.download_button("📥 Download Chart", buf, file_name="line_chart.png", mime="image/png")


def show_progress_config():
    """Progress bar configuration - FULLY IMPLEMENTED"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        title = st.text_input("Title", value="Project Progress", key="prog_title")
        num_bars = st.number_input("Number of Progress Bars", min_value=1, max_value=6, value=3, key="prog_num")
    
    with col2:
        color = st.color_picker("Bar Color", value="#667eea", key="prog_color")
        show_percentage = st.checkbox("Show Percentage", value=True, key="prog_pct")
    
    # Data input
    st.markdown("**📊 Progress Items**")
    
    items = []
    for i in range(num_bars):
        col1, col2 = st.columns(2)
        with col1:
            label = st.text_input(f"Item {i+1}", value=f"Task {i+1}", key=f"prog_label_{i}")
        with col2:
            value = st.slider(f"Progress {i+1}", 0, 100, 50 + i*15, key=f"prog_value_{i}")
        items.append({'label': label, 'value': value})
    
    if st.button("🎨 Generate Progress Bars", use_container_width=True, type="primary"):
        fig, ax = plt.subplots(figsize=(10, 2 + num_bars * 1.5))
        
        y_positions = range(len(items))[::-1]
        
        for idx, (item, y_pos) in enumerate(zip(items, y_positions)):
            # Background bar
            ax.barh(y_pos, 100, color='#e5e7eb', height=0.6)
            # Progress bar
            ax.barh(y_pos, item['value'], color=color, height=0.6)
            
            # Label
            ax.text(-5, y_pos, item['label'], ha='right', va='center', fontsize=11, fontweight='500')
            
            # Percentage
            if show_percentage:
                ax.text(item['value'] + 2, y_pos, f"{item['value']}%", 
                       ha='left', va='center', fontsize=10, fontweight='bold')
        
        ax.set_xlim(-50, 110)
        ax.set_ylim(-0.5, len(items) - 0.5)
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20, loc='left')
        ax.axis('off')
        
        plt.tight_layout()
        st.pyplot(fig)
        
        # Download button
        buf = BytesIO()
        fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
        buf.seek(0)
        st.download_button("📥 Download Chart", buf, file_name="progress_bars.png", mime="image/png")


def show_timeline_config():
    """Timeline configuration - FULLY IMPLEMENTED"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        title = st.text_input("Timeline Title", value="Project Milestones", key="time_title")
        orientation = st.radio("Orientation", ["Horizontal", "Vertical"], key="time_orient")
    
    with col2:
        num_events = st.number_input("Number of Events", min_value=2, max_value=8, value=5, key="time_events")
        color_scheme = st.selectbox("Color Scheme", ["Blue", "Purple", "Green", "Rainbow"], key="time_colors")
    
    # Data input
    st.markdown("**📅 Events**")
    
    events = []
    for i in range(num_events):
        col1, col2 = st.columns(2)
        with col1:
            date = st.text_input(f"Date {i+1}", value=f"Phase {i+1}", key=f"time_date_{i}")
        with col2:
            event = st.text_input(f"Event {i+1}", value=f"Milestone {i+1}", key=f"time_event_{i}")
        events.append({'date': date, 'event': event})
    
    if st.button("🎨 Generate Timeline", use_container_width=True, type="primary"):
        colors = get_color_palette(color_scheme, len(events))
        
        if orientation == "Horizontal":
            fig, ax = plt.subplots(figsize=(14, 4))
            
            # Draw main line
            ax.axhline(y=0.5, color='#cbd5e1', linewidth=3, zorder=1)
            
            for idx, event in enumerate(events):
                x_pos = idx / (len(events) - 1) if len(events) > 1 else 0.5
                
                # Circle marker
                ax.scatter(x_pos, 0.5, s=200, color=colors[idx], zorder=3, edgecolors='white', linewidths=2)
                
                # Event text (alternating above/below)
                y_offset = 0.15 if idx % 2 == 0 else -0.15
                va = 'bottom' if idx % 2 == 0 else 'top'
                
                ax.text(x_pos, 0.5 + y_offset, event['event'], ha='center', va=va, 
                       fontsize=10, fontweight='bold', wrap=True)
                ax.text(x_pos, 0.5 - y_offset, event['date'], ha='center', 
                       va='top' if idx % 2 == 0 else 'bottom',
                       fontsize=9, color='#64748b')
            
            ax.set_xlim(-0.1, 1.1)
            ax.set_ylim(0, 1)
            
        else:  # Vertical
            fig, ax = plt.subplots(figsize=(8, 2 + len(events) * 1.5))
            
            # Draw main line
            ax.axvline(x=0.3, color='#cbd5e1', linewidth=3, zorder=1)
            
            for idx, event in enumerate(events[::-1]):
                y_pos = idx / (len(events) - 1) if len(events) > 1 else 0.5
                
                # Circle marker
                ax.scatter(0.3, y_pos, s=200, color=colors[len(events) - 1 - idx], 
                          zorder=3, edgecolors='white', linewidths=2)
                
                # Event text
                ax.text(0.35, y_pos, event['event'], ha='left', va='center', 
                       fontsize=10, fontweight='bold')
                ax.text(0.25, y_pos, event['date'], ha='right', va='center',
                       fontsize=9, color='#64748b')
            
            ax.set_xlim(0, 1)
            ax.set_ylim(-0.1, 1.1)
        
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.axis('off')
        
        plt.tight_layout()
        st.pyplot(fig)
        
        # Download button
        buf = BytesIO()
        fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
        buf.seek(0)
        st.download_button("📥 Download Chart", buf, file_name="timeline.png", mime="image/png")
