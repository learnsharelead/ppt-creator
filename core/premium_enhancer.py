"""
Premium PPT Enhancer - Transforms existing PPTs to premium quality
Based on exact analysis of PGDM_Training_FULL_FILL.pptx
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import copy

class PremiumEnhancer:
    """
    Transforms existing PowerPoint files to premium quality
    matching reference design standards
    """
    
    # Premium colors from reference PGDM_Training_FULL_FILL.pptx
    COLORS = {
        'dark_bg': RGBColor(30, 41, 59),       # 1E293B - Dark slate background
        'indigo': RGBColor(99, 102, 241),       # 6366F1 - Primary accent
        'purple': RGBColor(139, 92, 246),       # 8B5CF6 - Secondary accent
        'cyan': RGBColor(6, 182, 212),          # 06B6D4 - Cyan accent
        'amber': RGBColor(245, 158, 11),        # F59E0B - Warning/highlight
        'green': RGBColor(16, 185, 129),        # 10B981 - Success/positive
        'white': RGBColor(255, 255, 255),       # FFFFFF - White
        'text_dark': RGBColor(30, 41, 59),      # 1E293B - Dark text
    }
    
    # Color rotation for variety
    ACCENT_ROTATION = ['indigo', 'purple', 'cyan', 'amber', 'green']
    
    def __init__(self):
        """Initialize enhancer"""
        self.prs = None
        self.original_path = None
        
    def load(self, file_path: str):
        """Load presentation for enhancement"""
        self.original_path = file_path
        self.prs = Presentation(file_path)
        
        # Set to standard widescreen size if not already
        if self.prs.slide_width.inches < 13:
            self.prs.slide_width = Inches(13.33)
            self.prs.slide_height = Inches(7.5)
    
    def _extract_slide_content(self, slide) -> Dict:
        """Extract text content from a slide"""
        title = ""
        subtitle = ""
        bullets = []
        
        # Find title (topmost text or placeholder)
        title_shape = None
        min_top = float('inf')
        
        for shape in slide.shapes:
            if shape.has_text_frame:
                text = shape.text_frame.text.strip()
                if text:
                    # Check for title placeholder (safely)
                    try:
                        if hasattr(shape, 'placeholder_format') and shape.placeholder_format:
                            pf_type = shape.placeholder_format.type
                            if pf_type == 1:  # Title
                                title = text
                                title_shape = shape
                                continue
                            elif pf_type == 2:  # Subtitle
                                subtitle = text
                                continue
                    except (ValueError, AttributeError):
                        pass  # Not a placeholder
                    
                    # Otherwise use position
                    if shape.top < min_top and not title:
                        min_top = shape.top
                        title = text
                        title_shape = shape
                    elif shape != title_shape:
                        # Extract paragraphs as bullets
                        for para in shape.text_frame.paragraphs:
                            para_text = para.text.strip()
                            if para_text and para_text != title:
                                bullets.append(para_text)
        
        return {
            'title': title,
            'subtitle': subtitle,
            'bullets': bullets,
            'has_images': any(s.shape_type == 13 for s in slide.shapes),
            'has_charts': any(hasattr(s, 'has_chart') and s.has_chart for s in slide.shapes)
        }
    
    def _clear_slide_for_premium(self, slide) -> List:
        """Remove old shapes but preserve important content"""
        preserved_shapes = []
        shapes_to_remove = []
        
        for shape in slide.shapes:
            # Keep images and charts
            if shape.shape_type == 13 or (hasattr(shape, 'has_chart') and shape.has_chart):
                preserved_shapes.append(shape)
            else:
                shapes_to_remove.append(shape)
        
        # Remove old shapes
        for shape in shapes_to_remove:
            try:
                sp = shape._element
                sp.getparent().remove(sp)
            except:
                pass
        
        return preserved_shapes

    def _get_accent_color(self, index: int) -> str:
        """Get accent color for slide index"""
        return self.ACCENT_ROTATION[index % len(self.ACCENT_ROTATION)]

    def _starts_with_emoji(self, text: str) -> bool:
        """Check if text starts with an emoji"""
        import re
        emoji_pattern = re.compile(
            "^[\\U0001F600-\\U0001F64F"
            "\\U0001F300-\\U0001F5FF"
            "\\U0001F680-\\U0001F6FF"
            "\\U0001F900-\\U0001F9FF"
            "\\U00002702-\\U000027B0"
            "]+", flags=re.UNICODE
        )
        return bool(emoji_pattern.match(text.strip()))

    def _add_emoji_to_bullet(self, text: str, index: int) -> str:
        """Add emoji prefix to bullet point if not already present"""
        if self._starts_with_emoji(text):
            return text
        
        # Add appropriate emoji
        emoji = self._get_emoji_for_bullet(text, index)
        # Clean text
        clean_text = text.lstrip('•▸◆○→- ')
        return f"{emoji}  {clean_text}"

    def _get_emoji_for_bullet(self, text: str, index: int) -> str:
        """Get appropriate emoji for bullet point based on content"""
        if not text:
            return self._get_rotating_emoji(index)
        
        text_lower = text.lower()
        # Keyword to emoji mapping
        emoji_map = {
            'build': '🏗️', 'create': '✨', 'develop': '🔧', 'design': '🎨',
            'data': '📊', 'report': '📋', 'team': '👥', 'user': '👤',
            'strategy': '🎯', 'plan': '📝', 'goal': '🏁', 'success': '🏆',
            'time': '⏰', 'schedule': '📅', 'money': '💰', 'cost': '💸',
        }
        
        for keyword, emoji in emoji_map.items():
            if keyword in text_lower:
                return emoji
        
        return self._get_rotating_emoji(index)

    def _get_rotating_emoji(self, index: int) -> str:
        """Get rotating emoji for visual variety"""
        emojis = ['📋', '✨', '🎯', '💡', '⭐', '🔹', '📌', '💎']
        return emojis[index % len(emojis)]

    def _get_icon_for_title(self, title: str) -> str:
        """Get appropriate icon for title"""
        if not title: return "💡"
        title_lower = title.lower()
        if 'intro' in title_lower: return "👋"
        if 'summary' in title_lower: return "📋"
        if 'thank' in title_lower: return "🙏"
        return "🚀"
    
    def _add_premium_title_slide(self, slide, content: Dict):
        """Add premium title slide design with enhanced visuals"""
        # Dark background
        bg = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            self.prs.slide_width, self.prs.slide_height
        )
        bg.fill.solid()
        bg.fill.fore_color.rgb = self.COLORS['dark_bg']
        bg.line.fill.background()
        self._send_to_back(slide, bg)
        
        # Decorative accent circle (top-right)
        accent1 = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            self.prs.slide_width - Inches(4), Inches(-2),
            Inches(6), Inches(6)
        )
        accent1.fill.solid()
        accent1.fill.fore_color.rgb = self.COLORS['indigo']
        accent1.line.fill.background()
        self._send_to_back(slide, accent1)
        
        # Decorative accent circle (bottom-left)
        accent2 = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(-1), self.prs.slide_height - Inches(2.5),
            Inches(4), Inches(4)
        )
        accent2.fill.solid()
        accent2.fill.fore_color.rgb = self.COLORS['purple']
        accent2.line.fill.background()
        self._send_to_back(slide, accent2)
        
        # Small accent circle (right side)
        accent3 = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            self.prs.slide_width - Inches(1.5), Inches(3),
            Inches(2), Inches(2)
        )
        accent3.fill.solid()
        accent3.fill.fore_color.rgb = self.COLORS['cyan']
        accent3.line.fill.background()
        self._send_to_back(slide, accent3)
        
        # Move background to very back
        self._send_to_back(slide, bg)
        
        # Title with emoji
        if content['title']:
            title_text = content['title']
            if not self._starts_with_emoji(title_text):
                title_text = "🚀 " + title_text
            
            title_box = slide.shapes.add_textbox(
                Inches(0.8), Inches(1.8),
                Inches(11.33), Inches(1.5)
            )
            tf = title_box.text_frame
            tf.text = title_text
            tf.word_wrap = True
            
            p = tf.paragraphs[0]
            p.font.size = Pt(60)
            p.font.color.rgb = self.COLORS['white']
            p.font.bold = True
        
        # Subtitle / bullets with emojis
        if content['subtitle'] or content['bullets']:
            if content['subtitle']:
                sub_lines = [content['subtitle']]
            else:
                sub_lines = content['bullets'][:3]
            
            sub_box = slide.shapes.add_textbox(
                Inches(1.0), Inches(3.8),
                Inches(11.33), Inches(2.5)
            )
            tf = sub_box.text_frame
            tf.word_wrap = True
            
            for idx, line in enumerate(sub_lines):
                para = tf.add_paragraph() if idx > 0 else tf.paragraphs[0]
                para.text = self._add_emoji_to_bullet(line, idx)
                para.font.size = Pt(28)
                para.font.color.rgb = self.COLORS['cyan']
                para.space_before = Pt(6)
    
    def _add_premium_content_slide(self, slide, content: Dict, accent_index: int):
        """Add premium content slide design with multi-column support"""
        accent_name = self._get_accent_color(accent_index)
        color = self.COLORS[accent_name]
        
        # 1. Header bar
        header = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            self.prs.slide_width, Inches(1.2)
        )
        header.fill.solid()
        header.fill.fore_color.rgb = color
        header.line.fill.background()
        
        # 2. Header title with emoji
        if content['title']:
            title_text = content['title']
            icon = self._get_icon_for_title(title_text)
            if not self._starts_with_emoji(title_text):
                title_text = f"{icon} {title_text}"
            
            title_box = slide.shapes.add_textbox(
                Inches(0.5), Inches(0.3),
                Inches(12.0), Inches(0.7)
            )
            tf = title_box.text_frame
            tf.text = title_text
            
            p = tf.paragraphs[0]
            p.font.size = Pt(44)
            p.font.color.rgb = self.COLORS['white']
            p.font.bold = True
            
        # 3. Determine Layout (1, 2, or 3 columns)
        bullets = content['bullets']
        num_bullets = len(bullets)
        
        # Split bullets into columns
        columns = []
        if num_bullets > 6:
            # Split into 2 columns if many bullets
            mid = (num_bullets + 1) // 2
            columns = [bullets[:mid], bullets[mid:]]
        elif num_bullets > 0:
            columns = [bullets]
        else:
            columns = [["No content provided. Add details here."]]

        num_cols = len(columns)
        
        # Layout coordinates based on number of columns
        if num_cols == 1:
            col_widths = [Inches(11.3)]
            col_lefts = [Inches(1.0)]
        elif num_cols == 2:
            col_widths = [Inches(6.0), Inches(6.0)]
            col_lefts = [Inches(0.5), Inches(6.8)]
        else: # 3 columns
            col_widths = [Inches(4.0), Inches(4.0), Inches(4.0)]
            col_lefts = [Inches(0.4), Inches(4.6), Inches(8.8)]

        # 4. Draw Columns
        for i, col_bullets in enumerate(columns):
            left = col_lefts[i]
            width = col_widths[i]
            top = Inches(1.8)
            height = Inches(5.0)
            
            # Use rotating colors for multiple columns
            col_accent = self._get_accent_color(accent_index + i)
            col_accent_rgb = self.COLORS[col_accent]
            
            # Card shadow
            shadow = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE,
                left + Inches(0.05), top + Inches(0.05),
                width, height
            )
            shadow.fill.solid()
            shadow.fill.fore_color.rgb = RGBColor(200, 200, 200)
            shadow.line.fill.background()
            
            # Content card
            card = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE,
                left, top,
                width, height
            )
            card.fill.solid()
            card.fill.fore_color.rgb = self.COLORS['white']
            card.line.fill.background()
            
            # Icon circle
            icon_circle = slide.shapes.add_shape(
                MSO_SHAPE.OVAL,
                left + Inches(0.2), top + Inches(0.2),
                Inches(0.8), Inches(0.8)
            )
            icon_circle.fill.solid()
            icon_circle.fill.fore_color.rgb = col_accent_rgb
            icon_circle.line.fill.background()
            
            # Icon text
            icon = self._get_emoji_for_bullet(col_bullets[0] if col_bullets else "", i)
            icon_box = slide.shapes.add_textbox(
                left + Inches(0.2), top + Inches(0.25),
                Inches(0.8), Inches(0.8)
            )
            tf = icon_box.text_frame
            tf.text = icon
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            p.font.size = Pt(28)
            
            # Section Title
            section_title = f"Section {i+1}" if num_cols > 1 else "Key Points"
            section_box = slide.shapes.add_textbox(
                left + Inches(1.15), top + Inches(0.15),
                width - Inches(1.5), Inches(0.6)
            )
            tf = section_box.text_frame
            tf.text = section_title
            p = tf.paragraphs[0]
            p.font.size = Pt(28)
            p.font.color.rgb = col_accent_rgb
            p.font.bold = True
            
            # Bullets
            content_box = slide.shapes.add_textbox(
                left + Inches(0.35), top + Inches(1.1),
                width - Inches(0.7), height - Inches(1.3)
            )
            tf = content_box.text_frame
            tf.word_wrap = True
            
            for b_idx, bullet in enumerate(col_bullets):
                para = tf.add_paragraph()
                para.text = self._add_emoji_to_bullet(bullet, b_idx)
                para.font.size = Pt(22 if num_cols == 1 else 18)
                para.font.color.rgb = self.COLORS['text_dark']
                para.space_before = Pt(8)
            
            # Clean up empty first paragraph
            if tf.paragraphs[0].text == '':
                p_elt = tf.paragraphs[0]._element
                p_elt.getparent().remove(p_elt)
    
    def _send_to_back(self, slide, shape):
        """Send shape to back of slide"""
        try:
            spTree = slide.shapes._spTree
            spTree.remove(shape._element)
            spTree.insert(2, shape._element)
        except:
            pass
    
    def enhance_all_slides(self) -> int:
        """Enhance all slides with premium design"""
        if self.prs is None:
            return 0
        
        enhanced = 0
        total = len(self.prs.slides)
        
        for idx, slide in enumerate(self.prs.slides):
            # Extract content first
            content = self._extract_slide_content(slide)
            
            # Clear old design
            preserved = self._clear_slide_for_premium(slide)
            
            # Apply premium design
            if idx == 0:
                # Title slide
                self._add_premium_title_slide(slide, content)
            else:
                # Content slide
                self._add_premium_content_slide(slide, content, idx)
            
            enhanced += 1
        
        return enhanced
    
    def save(self, output_path: str = None) -> str:
        """Save enhanced presentation"""
        if self.prs is None:
            raise ValueError("No presentation loaded")
        
        if output_path is None:
            orig = Path(self.original_path)
            output_path = str(orig.parent / f"{orig.stem}_premium{orig.suffix}")
        
        self.prs.save(output_path)
        return output_path


def enhance_to_premium(input_path: str, output_path: str = None) -> str:
    """
    Convenience function to enhance a presentation to premium quality
    """
    enhancer = PremiumEnhancer()
    enhancer.load(input_path)
    enhancer.enhance_all_slides()
    return enhancer.save(output_path)


# Test
if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        # Test with sample
        Path("data/uploads").mkdir(parents=True, exist_ok=True)
        input_file = "data/uploads/test.pptx"
    
    print(f"🎨 Enhancing: {input_file}")
    output = enhance_to_premium(input_file)
    print(f"✅ Premium PPT saved: {output}")
