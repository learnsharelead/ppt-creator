"""
PowerPoint Generator - Creates PPTX files from AI-generated content
Uses python-pptx for professional presentations
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import nsmap
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
import io
import os

from .gemini_client import PresentationStructure, SlideContent
from .emoji_manager import EmojiManager


class PPTGenerator:
    """Professional PowerPoint Generator with styling and layouts"""
    
    # Color schemes
    COLOR_SCHEMES = {
        'corporate_blue': {
            'primary': RGBColor(0, 51, 102),
            'secondary': RGBColor(0, 102, 204),
            'accent': RGBColor(0, 163, 224),
            'background': RGBColor(255, 255, 255),
            'text': RGBColor(44, 62, 80)
        },
        'executive_gray': {
            'primary': RGBColor(44, 62, 80),
            'secondary': RGBColor(127, 140, 141),
            'accent': RGBColor(52, 152, 219),
            'background': RGBColor(236, 240, 241),
            'text': RGBColor(44, 62, 80)
        },
        'success_green': {
            'primary': RGBColor(39, 174, 96),
            'secondary': RGBColor(34, 153, 84),
            'accent': RGBColor(26, 188, 156),
            'background': RGBColor(232, 248, 245),
            'text': RGBColor(30, 132, 73)
        },
        'innovation_purple': {
            'primary': RGBColor(142, 68, 173),
            'secondary': RGBColor(155, 89, 182),
            'accent': RGBColor(231, 76, 60),
            'background': RGBColor(244, 236, 247),
            'text': RGBColor(74, 35, 90)
        },
        'energy_orange': {
            'primary': RGBColor(230, 126, 34),
            'secondary': RGBColor(211, 84, 0),
            'accent': RGBColor(243, 156, 18),
            'background': RGBColor(254, 245, 231),
            'text': RGBColor(126, 81, 9)
        },
        'tech_dark': {
            'primary': RGBColor(108, 92, 231),
            'secondary': RGBColor(0, 206, 201),
            'accent': RGBColor(9, 132, 227),
            'background': RGBColor(30, 39, 46),
            'text': RGBColor(255, 255, 255)
        },
        'indigo_slate': {
            'primary': RGBColor(30, 41, 59),    # #1E293B - Dark Slate
            'header': RGBColor(99, 102, 241),   # #6366F1 - Indigo Header
            'secondary': RGBColor(255, 255, 255), # White boxes
            'accent': RGBColor(99, 102, 241),    # Standardized accent
            'text': RGBColor(30, 41, 59),       # Standardized text
            'accent_purple': RGBColor(139, 92, 246),
            'accent_cyan': RGBColor(6, 182, 212),
            'accent_orange': RGBColor(245, 158, 11),
            'accent_green': RGBColor(16, 185, 129),
            'background': RGBColor(248, 250, 252)
        }
    }
    
    def __init__(self):
        """Initialize the PPT Generator"""
        self.prs = None
        self.emoji_manager = EmojiManager()
        self.current_scheme = 'indigo_slate'
        self.emoji_intensity = 2  # moderate
    
    def create_presentation(
        self,
        structure: PresentationStructure,
        color_scheme: str = 'indigo_slate',
        style: str = 'premium_modern',
        emoji_intensity: int = 2,
        output_path: Optional[str] = None
    ) -> str:
        """Create a complete PowerPoint presentation"""
        self.prs = Presentation()
        self.current_scheme = color_scheme if color_scheme in self.COLOR_SCHEMES else 'indigo_slate'
        self.current_style = style
        self.emoji_intensity = emoji_intensity
        
        # Set slide dimensions (16:9 widescreen)
        self.prs.slide_width = Inches(13.333)
        self.prs.slide_height = Inches(7.5)
        
        # Create slides based on structure
        for i, slide_content in enumerate(structure.slides):
            if i == 0:
                self._create_title_slide(structure.title, structure.subtitle)
            elif slide_content.slide_type == 'summary':
                self._create_summary_slide(slide_content)
            elif slide_content.slide_type == 'cta':
                self._create_cta_slide(slide_content)
            elif slide_content.slide_type == 'data':
                self._create_data_slide(slide_content)
            else:
                self._create_content_slide(slide_content)
        
        # Save presentation
        if output_path is None:
            output_dir = Path(__file__).parent.parent / 'output'
            output_dir.mkdir(parents=True, exist_ok=True)
            safe_title = "".join(c for c in structure.title if c.isalnum() or c in ' -_').strip()[:50]
            output_path = str(output_dir / f"{safe_title}.pptx")
        
        self.prs.save(output_path)
        return output_path
    
    def _get_colors(self) -> Dict[str, RGBColor]:
        """Get current color scheme"""
        return self.COLOR_SCHEMES.get(self.current_scheme, self.COLOR_SCHEMES['indigo_slate'])
    
    def _add_background(self, slide, use_gradient: bool = True):
        """Add styled background to slide"""
        colors = self._get_colors()
        background = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            self.prs.slide_width, self.prs.slide_height
        )
        background.fill.solid()
        background.fill.fore_color.rgb = colors['background']
        background.line.fill.background()
        
        # Send to back
        spTree = slide.shapes._spTree
        sp = background._element
        spTree.remove(sp)
        spTree.insert(2, sp)
    
    def _format_title_with_emoji(self, title: str) -> str:
        """Add emojis to title based on intensity"""
        return self.emoji_manager.format_title_with_emojis(title, self.emoji_intensity)
    
    def _create_title_slide(self, title: str, subtitle: str):
        """Create an impressive title slide matching Reference Slide 1"""
        slide_layout = self.prs.slide_layouts[6]  # Blank layout
        slide = self.prs.slides.add_slide(slide_layout)
        colors = self._get_colors()
        
        is_premium = self.current_style == 'premium_modern' or self.current_scheme == 'indigo_slate'
        
        # Check for asset image
        bg_image_path = Path(__file__).parent / 'assets' / 'title_bg.jpg'
        has_bg_image = bg_image_path.exists()
        
        if is_premium:
            if has_bg_image:
                slide.shapes.add_picture(str(bg_image_path), 0, 0, self.prs.slide_width, self.prs.slide_height)
            else:
                # Full Dark Slate Background (Slide 1 pattern) fallback
                bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, self.prs.slide_width, self.prs.slide_height)
                bg.fill.solid()
                bg.fill.fore_color.rgb = colors['primary']
                bg.line.fill.background()
            
            # Title at Top (White, 60pt)
            title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.0), Inches(11.33), Inches(1.2))
            tf = title_box.text_frame
            p = tf.paragraphs[0]
            p.text = "🚀 " + title
            p.font.size = Pt(60)
            p.font.bold = True
            p.font.color.rgb = RGBColor(255, 255, 255)
            p.font.name = 'Segoe UI Semibold'
            
            # Subtitle/Target in Middle (Cyan, 32pt)
            sub_box = slide.shapes.add_textbox(Inches(1.0), Inches(3.47), Inches(11.33), Inches(2.0))
            tf = sub_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = subtitle
            p.font.size = Pt(32)
            p.font.color.rgb = colors.get('accent_cyan', RGBColor(6, 182, 212))
            p.font.name = 'Segoe UI'
            
            # Approach text at Bottom (White, 24pt)
            approach_box = slide.shapes.add_textbox(Inches(1.0), Inches(6.33), Inches(11.33), Inches(0.6))
            tf = approach_box.text_frame
            p = tf.paragraphs[0]
            p.text = "Approach: Strategic & Industry-Aligned"
            p.font.size = Pt(24)
            p.font.color.rgb = RGBColor(255, 255, 255)
            p.font.name = 'Segoe UI'
        else:
            # Default Layout code
            self._add_background(slide)
            title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12.333), Inches(2.0))
            tf = title_box.text_frame
            p = tf.paragraphs[0]
            p.text = title
            p.alignment = PP_ALIGN.CENTER
            p.font.size = Pt(54)
            p.font.color.rgb = colors['primary']
    
    def _create_content_slide(self, content: SlideContent):
        """Create a content slide with the exact reference layout"""
        slide_layout = self.prs.slide_layouts[6]
        slide = self.prs.slides.add_slide(slide_layout)
        colors = self._get_colors()
        
        is_premium = self.current_style == 'premium_modern' or self.current_scheme == 'indigo_slate'
        
        if is_premium:
            # 1. Indigo Header Bar
            header = slide.shapes.add_shape(
                MSO_SHAPE.RECTANGLE, 0, 0, self.prs.slide_width, Inches(1.2)
            )
            header.fill.solid()
            header.fill.fore_color.rgb = colors.get('header', colors['primary'])
            header.line.fill.background()
            
            # 2. Title in Header
            title_text = self._format_title_with_emoji(content.title)
            title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.7))
            tf = title_box.text_frame
            p = tf.paragraphs[0]
            p.text = title_text
            p.font.size = Pt(44)
            p.font.bold = True
            p.font.color.rgb = RGBColor(255, 255, 255)
            p.font.name = 'Segoe UI Semibold'
            
            # 3. Content Columns (Support 1, 2, or 3 columns based on content)
            # Distribute bullets into columns for premium look
            if isinstance(content.content, list):
                items = [str(x) for x in content.content if str(x).strip()]
            else:
                items = [x.strip() for x in str(content.content).split('\n') if x.strip()]
            
            # Force 3 columns if we have enough items, else 1 or 2
            if len(items) >= 3:
                # Distribute items into 3 chunks
                k, m = divmod(len(items), 3)
                sections = [items[i * k + min(i, m):(i + 1) * k + min(i + 1, m)] for i in range(3)]
                # Join back into strings for the text boxes
                sections = ["\n".join(s) for s in sections if s]
            else:
                sections = ["\n".join(items)]
            
            num_cols = min(len(sections), 3) if len(sections) > 1 else 1
            
            col_widths = [Inches(11.3), Inches(6.0), Inches(4.2)]
            col_width = col_widths[num_cols-1]
            gap = Inches(0.2)
            left_start = (self.prs.slide_width - (col_width * num_cols + gap * (num_cols-1))) / 2
            
            accent_colors = [colors.get('header', colors['secondary']), colors.get('accent_purple', colors['secondary']), colors.get('accent_cyan', colors['secondary'])]
            icons = ["💡", "📅", "⚙️"]
            titles = ["Highlights", "Structure", "Approach"]
            
            for i in range(num_cols):
                curr_left = left_start + i * (col_width + gap)
                
                # Rounded Box
                box = slide.shapes.add_shape(
                    MSO_SHAPE.ROUNDED_RECTANGLE, curr_left, Inches(1.8), col_width, Inches(5.0)
                )
                box.fill.solid()
                box.fill.fore_color.rgb = colors['secondary']
                box.line.color.rgb = colors.get('header', colors['primary'])
                box.line.width = Pt(1)
                
                # Icon Oval
                oval = slide.shapes.add_shape(
                    MSO_SHAPE.OVAL, curr_left + Inches(0.2), Inches(2.0), Inches(0.8), Inches(0.8)
                )
                oval.fill.solid()
                oval.fill.fore_color.rgb = accent_colors[i]
                oval.line.fill.background()
                
                # Icon Text
                icon_box = slide.shapes.add_textbox(curr_left + Inches(0.2), Inches(2.05), Inches(0.8), Inches(0.8))
                tf = icon_box.text_frame
                p = tf.paragraphs[0]
                p.text = icons[i] if i < len(icons) else "✨"
                p.font.size = Pt(28)
                p.alignment = PP_ALIGN.CENTER
                
                # Column Title
                t_box = slide.shapes.add_textbox(curr_left + Inches(1.15), Inches(1.95), col_width - Inches(1.5), Inches(0.6))
                tf = t_box.text_frame
                p = tf.paragraphs[0]
                p.text = titles[i] if i < len(titles) else "Details"
                p.font.size = Pt(28)
                p.font.color.rgb = accent_colors[i]
                p.font.bold = True
                
                # Body Text
                body_box = slide.shapes.add_textbox(curr_left + Inches(0.35), Inches(2.9), col_width - Inches(0.7), Inches(3.7))
                tf = body_box.text_frame
                tf.word_wrap = True
                curr_text = sections[i] if i < len(sections) else ""
                
                for line in curr_text.split('\n'):
                    if not line.strip(): continue
                    p = tf.add_paragraph()
                    p.text = line.strip()
                    p.level = 0
                    p.font.name = 'Segoe UI'
                    p.font.size = Pt(22)
                    p.font.color.rgb = colors.get('text', colors['primary'])
                    p.space_after = Pt(12)
        else:
            # Default Layout
            # Header accent
            header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, self.prs.slide_width, Inches(0.1))
            header.fill.solid()
            header.fill.fore_color.rgb = colors['primary']
            header.line.fill.background()
            
            # Title
            title_text = self._format_title_with_emoji(content.title)
            title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.333), Inches(0.8))
            tf = title_box.text_frame
            p = tf.paragraphs[0]
            p.text = title_text
            p.font.size = Pt(36)
            p.font.bold = True
            p.font.color.rgb = colors['primary']
            
            # Content
            bullets = self.emoji_manager.format_bullets_with_emojis(content.content, self.emoji_intensity)
            content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.733), Inches(5.2))
            tf = content_box.text_frame
            tf.word_wrap = True
            for i, bullet in enumerate(bullets):
                p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
                p.text = bullet
                p.level = 0
                p.font.size = Pt(18)
                p.font.color.rgb = colors.get('text', colors['primary'])
                p.space_after = Pt(10)
        
        # Add speaker notes
        if content.speaker_notes:
            notes_slide = slide.notes_slide
            notes_slide.notes_text_frame.text = content.speaker_notes
    
    def _create_summary_slide(self, content: SlideContent):
        """Create a summary/conclusion slide"""
        slide_layout = self.prs.slide_layouts[6]
        slide = self.prs.slides.add_slide(slide_layout)
        colors = self._get_colors()
        self._add_background(slide)
        
        is_premium = self.current_style == 'premium_modern' or self.current_scheme == 'indigo_slate'
        
        if is_premium:
            # Header Bar
            header = slide.shapes.add_shape(
                MSO_SHAPE.RECTANGLE, 0, 0, self.prs.slide_width, Inches(1.2)
            )
            header.fill.solid()
            header.fill.fore_color.rgb = colors['primary']
            header.line.fill.background()
            
            title_text = self._format_title_with_emoji(content.title)
            title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.15), Inches(12.0), Inches(0.9))
            tf = title_box.text_frame
            p = tf.paragraphs[0]
            p.text = title_text
            p.font.size = Pt(32)
            p.font.bold = True
            p.font.color.rgb = RGBColor(255, 255, 255)
            p.font.name = 'Segoe UI Semibold'
            p.alignment = PP_ALIGN.LEFT
        else:
            header = slide.shapes.add_shape(
                MSO_SHAPE.RECTANGLE, 0, 0, self.prs.slide_width, Inches(1.5)
            )
            header.fill.solid()
            header.fill.fore_color.rgb = colors['accent']
            header.line.fill.background()
            
            title_text = self._format_title_with_emoji(content.title)
            title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(12.333), Inches(1))
            tf = title_box.text_frame
            p = tf.paragraphs[0]
            p.text = title_text
            p.font.size = Pt(40)
            p.font.bold = True
            p.font.color.rgb = RGBColor(255, 255, 255)
            p.alignment = PP_ALIGN.CENTER
        
        # Summary items in boxes
        if isinstance(content.content, list):
             bullets = content.content[:5]
        else:
             bullets = [x.strip() for x in str(content.content).split('\n') if x.strip()][:5]
        
        y_pos = 1.8 if is_premium else 2.2
        
        for bullet in bullets:
            box = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE,
                Inches(1), Inches(y_pos),
                Inches(11.333), Inches(0.9)
            )
            box.fill.solid()
            box.fill.fore_color.rgb = colors['secondary']
            box.line.color.rgb = colors['accent']
            box.line.width = Pt(1)
            
            text_box = slide.shapes.add_textbox(Inches(1.3), Inches(y_pos + 0.15), Inches(10.7), Inches(0.6))
            tf = text_box.text_frame
            p = tf.paragraphs[0]
            emoji = self.emoji_manager.suggest_bullet_emoji(bullet)
            p.text = f"{emoji} {bullet}" if self.emoji_intensity > 0 else bullet
            p.font.size = Pt(20)
            p.font.color.rgb = colors['text'] if is_premium else RGBColor(255, 255, 255)
            p.font.name = 'Segoe UI' if is_premium else 'Arial'
            p.font.bold = is_premium
            y_pos += 1.05

    def _create_cta_slide(self, content: SlideContent):
        """Create a call-to-action/thank you slide"""
        slide_layout = self.prs.slide_layouts[6]
        slide = self.prs.slides.add_slide(slide_layout)
        colors = self._get_colors()
        self._add_background(slide)
        
        is_premium = self.current_style == 'premium_modern' or self.current_scheme == 'indigo_slate'
        
        # Check for asset image
        bg_image_path = Path(__file__).parent / 'assets' / 'end_bg.jpg'
        has_bg_image = bg_image_path.exists()

        if is_premium:
            if has_bg_image:
                 slide.shapes.add_picture(str(bg_image_path), 0, 0, self.prs.slide_width, self.prs.slide_height)
                 title_color = RGBColor(255, 255, 255)
                 circle_color = colors['secondary']
            else:
                # Full Dark Background for CTA
                background = slide.shapes.add_shape(
                    MSO_SHAPE.RECTANGLE, 0, 0, self.prs.slide_width, self.prs.slide_height
                )
                background.fill.solid()
                background.fill.fore_color.rgb = colors['primary']
                background.line.fill.background()
                title_color = RGBColor(255, 255, 255)
                circle_color = colors['secondary']
        else:
            title_color = colors['primary']
            circle_color = colors['secondary']

        circle = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(4.666), Inches(1.5), Inches(4), Inches(4)
        )
        circle.fill.solid()
        circle.fill.fore_color.rgb = circle_color
        circle.line.fill.background()
        
        celebration = self.emoji_manager.get_celebration_emojis(3) if self.emoji_intensity >= 2 else ""
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.8), Inches(12.333), Inches(1.2))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = f"{celebration}\nThank You!\n{celebration}".strip()
        p.font.size = Pt(54) if is_premium else Pt(48)
        p.font.bold = True
        p.font.color.rgb = colors['primary'] if not is_premium else colors['primary']
        # Fixed: contrast check
        if is_premium:
            p.font.color.rgb = colors['primary'] # The circle is secondary (light), so text should be primary (dark)
        else:
            p.font.color.rgb = RGBColor(255, 255, 255) # White on dark blue circle
        
        p.alignment = PP_ALIGN.CENTER
        
        # Contact info
        if content.content:
            contact_box = slide.shapes.add_textbox(
                Inches(0.5), Inches(5.5),
                Inches(12.333), Inches(1.5)
            )
            tf = contact_box.text_frame
            
            if isinstance(content.content, list):
                lines = content.content[:3]
            else:
                lines = [x.strip() for x in str(content.content).split('\n') if x.strip()][:3]
                
            for line in lines:
                p = tf.add_paragraph() if tf.paragraphs[0].text else tf.paragraphs[0]
                p.text = line
                p.font.size = Pt(18)
                p.font.color.rgb = RGBColor(255, 255, 255) if is_premium else colors['text']
                p.alignment = PP_ALIGN.CENTER
    
    def _create_data_slide(self, content: SlideContent):
        """Create a data/statistics slide"""
        # For now, create as content slide
        # Chart integration will be added by InfographicEngine
        self._create_content_slide(content)
    
    def get_presentation_bytes(self) -> bytes:
        """Get presentation as bytes for streaming"""
        if self.prs is None:
            raise ValueError("No presentation created")
        
        buffer = io.BytesIO()
        self.prs.save(buffer)
        buffer.seek(0)
        return buffer.read()
    
    def add_chart_to_slide(self, slide_index: int, chart_image_path: str):
        """Add a chart image to a specific slide"""
        if self.prs is None or slide_index >= len(self.prs.slides):
            return
        
        slide = self.prs.slides[slide_index]
        slide.shapes.add_picture(
            chart_image_path,
            Inches(6.5), Inches(1.8),
            Inches(6), Inches(4.5)
        )


# Convenience function
def create_ppt_from_structure(
    structure: PresentationStructure,
    output_path: str = None,
    color_scheme: str = 'indigo_slate',
    emoji_intensity: int = 2
) -> str:
    """Create a PowerPoint file from a presentation structure"""
    generator = PPTGenerator()
    return generator.create_presentation(
        structure, color_scheme, 'premium_modern', emoji_intensity, output_path
    )
