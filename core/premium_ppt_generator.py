"""
Premium PPT Generator - Extended with More Templates
Based on analysis of PGDM_Training_FULL_FILL.pptx
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_THEME_COLOR
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import os

class PremiumPPTGenerator:
    """
    Premium PowerPoint Generator matching reference design standards
    Extended with additional slide templates
    """
    
    # Premium color palette from reference
    COLORS = {
        'dark_bg': RGBColor(30, 41, 59),      # RGB(1E293B) - Dark slate
        'indigo': RGBColor(99, 102, 241),      # RGB(6366F1) - Indigo
        'purple': RGBColor(139, 92, 246),      # RGB(8B5CF6) - Purple
        'cyan': RGBColor(6, 182, 212),         # RGB(06B6D4) - Cyan
        'amber': RGBColor(245, 158, 11),       # RGB(F59E0B) - Amber
        'green': RGBColor(16, 185, 129),       # RGB(10B981) - Green
        'red': RGBColor(239, 68, 68),          # RGB(EF4444) - Red
        'white': RGBColor(255, 255, 255),      # RGB(FFFFFF) - White
        'text_dark': RGBColor(30, 41, 59),     # RGB(1E293B) - Dark text
        'gray': RGBColor(148, 163, 184),       # RGB(94A3B8) - Gray
    }
    
    # Color rotation for variety
    ACCENT_COLORS = ['indigo', 'purple', 'cyan', 'amber', 'green']
    
    def __init__(self):
        """Initialize premium PPT generator"""
        self.prs = Presentation()
        self.prs.slide_width = Inches(13.33)
        self.prs.slide_height = Inches(7.5)
        self.slide_count = 0
        
    def _get_accent_color(self, index: int = None) -> str:
        """Get accent color for slide (rotates through colors)"""
        if index is None:
            index = self.slide_count
        return self.ACCENT_COLORS[index % len(self.ACCENT_COLORS)]
    
    def create_title_slide(self, title: str, subtitle: str, tagline: str = ""):
        """Create premium title slide matching reference Slide 1"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])  # Blank layout
        
        # Dark background rectangle
        bg = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            Inches(13.33), Inches(7.5)
        )
        bg.fill.solid()
        bg.fill.fore_color.rgb = self.COLORS['dark_bg']
        bg.line.fill.background()
        
        # Title text box
        title_box = slide.shapes.add_textbox(
            Inches(0.8), Inches(0),
            Inches(11.33), Inches(1.2)
        )
        title_frame = title_box.text_frame
        title_frame.text = title
        title_frame.word_wrap = True
        
        # Title formatting
        title_para = title_frame.paragraphs[0]
        title_para.font.size = Pt(60)
        title_para.font.color.rgb = self.COLORS['white']
        title_para.font.bold = True
        
        # Subtitle text box
        subtitle_box = slide.shapes.add_textbox(
            Inches(1.0), Inches(3.47),
            Inches(11.33), Inches(2.0)
        )
        subtitle_frame = subtitle_box.text_frame
        subtitle_frame.text = subtitle
        subtitle_frame.word_wrap = True
        
        # Subtitle formatting
        subtitle_para = subtitle_frame.paragraphs[0]
        subtitle_para.font.size = Pt(32)
        subtitle_para.font.color.rgb = self.COLORS['cyan']
        
        # Tagline if provided
        if tagline:
            tagline_box = slide.shapes.add_textbox(
                Inches(1.0), Inches(6.33),
                Inches(11.33), Inches(0.6)
            )
            tagline_frame = tagline_box.text_frame
            tagline_frame.text = tagline
            
            tagline_para = tagline_frame.paragraphs[0]
            tagline_para.font.size = Pt(24)
            tagline_para.font.color.rgb = self.COLORS['white']
        
        self.slide_count += 1
        return slide
    
    def create_content_slide(self, title: str, content_items: List[str], 
                            header_color: str = None, icon: str = "💡"):
        """Create content slide with single card matching reference Slide 2"""
        if header_color is None:
            header_color = self._get_accent_color()
            
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        
        # Header rectangle
        header = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            Inches(13.33), Inches(1.2)
        )
        header.fill.solid()
        header.fill.fore_color.rgb = self.COLORS[header_color]
        header.line.fill.background()
        
        # Header text
        header_text = slide.shapes.add_textbox(
            Inches(0.5), Inches(0.3),
            Inches(12.0), Inches(0.7)
        )
        header_frame = header_text.text_frame
        header_frame.text = title
        
        header_para = header_frame.paragraphs[0]
        header_para.font.size = Pt(44)
        header_para.font.color.rgb = self.COLORS['white']
        header_para.font.bold = True
        
        # Content card (rounded rectangle)
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(1.0), Inches(1.8),
            Inches(11.3), Inches(5.0)
        )
        card.fill.solid()
        card.fill.fore_color.rgb = self.COLORS['white']
        card.line.fill.background()
        
        # Icon circle
        icon_circle = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(1.2), Inches(2.0),
            Inches(0.8), Inches(0.8)
        )
        icon_circle.fill.solid()
        icon_circle.fill.fore_color.rgb = self.COLORS[header_color]
        icon_circle.line.fill.background()
        
        # Icon text
        icon_text = slide.shapes.add_textbox(
            Inches(1.2), Inches(2.05),
            Inches(0.8), Inches(0.8)
        )
        icon_frame = icon_text.text_frame
        icon_frame.text = icon
        icon_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        
        icon_para = icon_frame.paragraphs[0]
        icon_para.alignment = PP_ALIGN.CENTER
        icon_para.font.size = Pt(28)
        
        # Section title
        section_title = slide.shapes.add_textbox(
            Inches(2.15), Inches(1.95),
            Inches(10.0), Inches(0.6)
        )
        section_frame = section_title.text_frame
        section_frame.text = "Key Points"
        
        section_para = section_frame.paragraphs[0]
        section_para.font.size = Pt(28)
        section_para.font.color.rgb = self.COLORS[header_color]
        section_para.font.bold = True
        
        # Content bullets
        content_text = slide.shapes.add_textbox(
            Inches(1.35), Inches(2.9),
            Inches(10.6), Inches(3.7)
        )
        content_frame = content_text.text_frame
        content_frame.word_wrap = True
        
        for item in content_items:
            p = content_frame.add_paragraph()
            p.text = item
            p.font.size = Pt(22)
            p.font.color.rgb = self.COLORS['text_dark']
            p.space_before = Pt(6)
        
        # Remove first empty paragraph
        if content_frame.paragraphs:
            content_frame.paragraphs[0]._element.getparent().remove(content_frame.paragraphs[0]._element)
        
        self.slide_count += 1
        return slide
    
    def create_two_column_slide(self, title: str, left_column: Dict, right_column: Dict,
                               header_color: str = None):
        """Create 2-column slide matching reference Slide 3"""
        if header_color is None:
            header_color = self._get_accent_color()
            
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        
        # Header rectangle
        header = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            Inches(13.33), Inches(1.2)
        )
        header.fill.solid()
        header.fill.fore_color.rgb = self.COLORS[header_color]
        header.line.fill.background()
        
        # Header text
        header_text = slide.shapes.add_textbox(
            Inches(0.5), Inches(0.3),
            Inches(12.0), Inches(0.7)
        )
        header_frame = header_text.text_frame
        header_frame.text = title
        
        header_para = header_frame.paragraphs[0]
        header_para.font.size = Pt(44)
        header_para.font.color.rgb = self.COLORS['white']
        header_para.font.bold = True
        
        # Two columns
        columns = [
            (left_column, 0.5, 6.0, 'purple'),
            (right_column, 6.8, 6.0, 'cyan')
        ]
        
        for col_data, left, width, color in columns:
            # Card
            card = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE,
                Inches(left), Inches(1.8),
                Inches(width), Inches(5.0)
            )
            card.fill.solid()
            card.fill.fore_color.rgb = self.COLORS['white']
            card.line.fill.background()
            
            # Icon circle
            icon_circle = slide.shapes.add_shape(
                MSO_SHAPE.OVAL,
                Inches(left + 0.2), Inches(2.0),
                Inches(0.8), Inches(0.8)
            )
            icon_circle.fill.solid()
            icon_circle.fill.fore_color.rgb = self.COLORS[color]
            icon_circle.line.fill.background()
            
            # Icon
            icon_text = slide.shapes.add_textbox(
                Inches(left + 0.2), Inches(2.05),
                Inches(0.8), Inches(0.8)
            )
            icon_frame = icon_text.text_frame
            icon_frame.text = col_data.get('icon', '📂')
            icon_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
            
            icon_para = icon_frame.paragraphs[0]
            icon_para.alignment = PP_ALIGN.CENTER
            icon_para.font.size = Pt(28)
            
            # Column title
            col_title = slide.shapes.add_textbox(
                Inches(left + 1.15), Inches(1.95),
                Inches(width - 1.3), Inches(0.6)
            )
            col_title_frame = col_title.text_frame
            col_title_frame.text = col_data.get('title', '')
            
            col_title_para = col_title_frame.paragraphs[0]
            col_title_para.font.size = Pt(28)
            col_title_para.font.color.rgb = self.COLORS[color]
            col_title_para.font.bold = True
            
            # Content
            content = slide.shapes.add_textbox(
                Inches(left + 0.35), Inches(2.9),
                Inches(width - 0.7), Inches(3.7)
            )
            content_frame = content.text_frame
            content_frame.word_wrap = True
            
            for item in col_data.get('items', []):
                p = content_frame.add_paragraph()
                p.text = item
                p.font.size = Pt(22)
                p.font.color.rgb = self.COLORS['text_dark']
                p.space_before = Pt(6)
            
            # Remove first empty paragraph
            if content_frame.paragraphs:
                content_frame.paragraphs[0]._element.getparent().remove(content_frame.paragraphs[0]._element)
        
        self.slide_count += 1
        return slide
    
    def create_three_column_slide(self, title: str, columns: List[Dict],
                                  header_color: str = None):
        """Create 3-column slide matching reference Slide 5"""
        if header_color is None:
            header_color = self._get_accent_color()
            
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        
        # Header rectangle
        header = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            Inches(13.33), Inches(1.2)
        )
        header.fill.solid()
        header.fill.fore_color.rgb = self.COLORS[header_color]
        header.line.fill.background()
        
        # Header text
        header_text = slide.shapes.add_textbox(
            Inches(0.5), Inches(0.3),
            Inches(12.0), Inches(0.7)
        )
        header_frame = header_text.text_frame
        header_frame.text = title
        
        header_para = header_frame.paragraphs[0]
        header_para.font.size = Pt(44)
        header_para.font.color.rgb = self.COLORS['white']
        header_para.font.bold = True
        
        # Column positions and widths
        col_positions = [
            (0.3, 4.2),   # Column 1
            (4.6, 4.0),   # Column 2
            (8.7, 4.2)    # Column 3
        ]
        
        col_colors = ['purple', 'amber', 'green']
        
        for idx, (col_data, (left, width), color) in enumerate(zip(columns, col_positions, col_colors)):
            # Card
            card = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE,
                Inches(left), Inches(1.5),
                Inches(width), Inches(5.5)
            )
            card.fill.solid()
            card.fill.fore_color.rgb = self.COLORS['white']
            card.line.fill.background()
            
            # Icon circle
            icon_circle = slide.shapes.add_shape(
                MSO_SHAPE.OVAL,
                Inches(left + 0.2), Inches(1.7),
                Inches(0.8), Inches(0.8)
            )
            icon_circle.fill.solid()
            icon_circle.fill.fore_color.rgb = self.COLORS[color]
            icon_circle.line.fill.background()
            
            # Icon
            icon_text = slide.shapes.add_textbox(
                Inches(left + 0.2), Inches(1.75),
                Inches(0.8), Inches(0.8)
            )
            icon_frame = icon_text.text_frame
            icon_frame.text = col_data.get('icon', '📂')
            icon_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
            
            icon_para = icon_frame.paragraphs[0]
            icon_para.alignment = PP_ALIGN.CENTER
            icon_para.font.size = Pt(28)
            
            # Column title
            col_title = slide.shapes.add_textbox(
                Inches(left + 1.15), Inches(1.65),
                Inches(width - 1.3), Inches(0.6)
            )
            col_title_frame = col_title.text_frame
            col_title_frame.text = col_data.get('title', '')
            
            col_title_para = col_title_frame.paragraphs[0]
            col_title_para.font.size = Pt(28)
            col_title_para.font.color.rgb = self.COLORS[color]
            col_title_para.font.bold = True
            
            # Content
            content = slide.shapes.add_textbox(
                Inches(left + 0.35), Inches(2.6),
                Inches(width - 0.7), Inches(4.2)
            )
            content_frame = content.text_frame
            content_frame.word_wrap = True
            
            for item in col_data.get('items', []):
                p = content_frame.add_paragraph()
                p.text = item
                p.font.size = Pt(22)
                p.font.color.rgb = self.COLORS['text_dark']
                p.space_before = Pt(6)
            
            # Remove first empty paragraph
            if content_frame.paragraphs:
                content_frame.paragraphs[0]._element.getparent().remove(content_frame.paragraphs[0]._element)
        
        self.slide_count += 1
        return slide
    
    def create_section_divider(self, section_title: str, subtitle: str = "",
                               color: str = None):
        """Create a section divider slide"""
        if color is None:
            color = self._get_accent_color()
            
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        
        # Full colored background
        bg = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            Inches(13.33), Inches(7.5)
        )
        bg.fill.solid()
        bg.fill.fore_color.rgb = self.COLORS[color]
        bg.line.fill.background()
        
        # Section title
        title_box = slide.shapes.add_textbox(
            Inches(1.0), Inches(2.5),
            Inches(11.33), Inches(1.5)
        )
        title_frame = title_box.text_frame
        title_frame.text = section_title
        title_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        
        title_para = title_frame.paragraphs[0]
        title_para.alignment = PP_ALIGN.CENTER
        title_para.font.size = Pt(72)
        title_para.font.color.rgb = self.COLORS['white']
        title_para.font.bold = True
        
        # Subtitle if provided
        if subtitle:
            subtitle_box = slide.shapes.add_textbox(
                Inches(1.0), Inches(4.5),
                Inches(11.33), Inches(0.8)
            )
            subtitle_frame = subtitle_box.text_frame
            subtitle_frame.text = subtitle
            
            subtitle_para = subtitle_frame.paragraphs[0]
            subtitle_para.alignment = PP_ALIGN.CENTER
            subtitle_para.font.size = Pt(32)
            subtitle_para.font.color.rgb = self.COLORS['white']
        
        self.slide_count += 1
        return slide
    
    def create_thank_you_slide(self, message: str = "Thank You! 🙏",
                              contact_info: List[str] = None):
        """Create a thank you / closing slide"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        
        # Dark background
        bg = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            Inches(13.33), Inches(7.5)
        )
        bg.fill.solid()
        bg.fill.fore_color.rgb = self.COLORS['dark_bg']
        bg.line.fill.background()
        
        # Thank you message
        msg_box = slide.shapes.add_textbox(
            Inches(1.0), Inches(2.0),
            Inches(11.33), Inches(2.0)
        )
        msg_frame = msg_box.text_frame
        msg_frame.text = message
        msg_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        
        msg_para = msg_frame.paragraphs[0]
        msg_para.alignment = PP_ALIGN.CENTER
        msg_para.font.size = Pt(72)
        msg_para.font.color.rgb = self.COLORS['white']
        msg_para.font.bold = True
        
        # Contact info if provided
        if contact_info:
            contact_box = slide.shapes.add_textbox(
                Inches(1.0), Inches(5.0),
                Inches(11.33), Inches(1.5)
            )
            contact_frame = contact_box.text_frame
            contact_frame.word_wrap = True
            
            for info in contact_info:
                p = contact_frame.add_paragraph()
                p.text = info
                p.alignment = PP_ALIGN.CENTER
                p.font.size = Pt(24)
                p.font.color.rgb = self.COLORS['cyan']
                p.space_before = Pt(6)
            
            # Remove first empty paragraph
            if contact_frame.paragraphs:
                contact_frame.paragraphs[0]._element.getparent().remove(contact_frame.paragraphs[0]._element)
        
        self.slide_count += 1
        return slide
    
    def save(self, output_path: str = None):
        """Save the presentation"""
        if output_path is None:
            output_dir = Path("output")
            output_dir.mkdir(exist_ok=True)
            output_path = output_dir / "Premium_Presentation.pptx"
        
        self.prs.save(output_path)
        return str(output_path)


# Example usage
if __name__ == '__main__':
    print("🎨 Creating Premium PPT with All Templates...")
    
    gen = PremiumPPTGenerator()
    
    # Slide 1: Title
    gen.create_title_slide(
        title="🚀 AI-Powered Presentation System",
        subtitle="Target: Modern Professionals\n🎯 Objective: Create stunning, professional presentations\nCoverage: Complete design system with premium quality",
        tagline="Approach: Premium, Strategic & Industry-Aligned"
    )
    
    # Slide 2: Section divider
    gen.create_section_divider(
        section_title="📊 Overview",
        subtitle="Understanding the System"
    )
    
    # Slide 3: Content slide
    gen.create_content_slide(
        title="🎯 Why This Matters?",
        content_items=[
            "📋 Traditional presentations lack visual appeal",
            "🤝 Audiences expect professionalism & engagement",
            "💎 Top companies use premium design standards",
            "✨ Stand out with modern, beautiful slides",
            "🚀 Save time with automated generation"
        ],
        icon="💡"
    )
    
    # Slide 4: Two columns
    gen.create_two_column_slide(
        title="🏗️ System Architecture",
        left_column={
            'title': 'Frontend',
            'icon': '🎨',
            'items': [
                '• Modern web interface',
                '• Streamlit-based UI',
                '• Real-time preview',
                '• Mobile responsive'
            ]
        },
        right_column={
            'title': 'Backend',
            'icon': '⚙️',
            'items': [
                '• AI-powered generation',
                '• Premium templates',
                '• Smart formatting',
                '• Export capabilities'
            ]
        }
    )
    
    # Slide 5: Three columns
    gen.create_three_column_slide(
        title="🔍 Key Features",
        columns=[
            {
                'title': 'Topics',
                'icon': '📂',
                'items': [
                    '👤 AI-powered content',
                    '📍 Smart design system',
                    '🧠 Professional templates',
                    '🎨 Premium styling'
                ]
            },
            {
                'title': 'How',
                'icon': '🛠️',
                'items': [
                    '📊 Automated generation',
                    '🎨 Premium styling',
                    '✨ One-click creation',
                    '💾 Easy export'
                ]
            },
            {
                'title': 'Outcome',
                'icon': '✅',
                'items': [
                    '🎯 Beautiful presentations',
                    '⚡ Save time & effort',
                    '💼 Professional quality',
                    '🚀 Impress audiences'
                ]
            }
        ]
    )
    
    # Slide 6: Thank you
    gen.create_thank_you_slide(
        message="Thank You! 🙏",
        contact_info=[
            "📧 contact@example.com",
            "🌐 www.example.com",
            "💼 LinkedIn: /company/example"
        ]
    )
    
    output = gen.save()
    print(f"✅ Premium PPT created: {output}")
    print(f"📊 Total slides: {gen.slide_count}")
