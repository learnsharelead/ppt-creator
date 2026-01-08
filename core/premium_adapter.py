"""
Premium PPT Generator Adapter
Converts AI-generated content to premium slides
"""
from core.premium_ppt_generator import PremiumPPTGenerator
from core.gemini_client import PresentationStructure, SlideContent
from typing import Optional
from pathlib import Path

class PremiumPPTAdapter:
    """
    Adapter to convert AI-generated presentation structure to premium slides
    """
    
    # Map slide types to icons
    SLIDE_ICONS = {
        'title': '🚀',
        'overview': '📊',
        'introduction': '👋',
        'problem': '❓',
        'solution': '💡',
        'features': '✨',
        'benefits': '🎯',
        'how_it_works': '⚙️',
        'architecture': '🏗️',
        'technology': '💻',
        'timeline': '📅',
        'roadmap': '🗺️',
        'team': '👥',
        'pricing': '💰',
        'conclusion': '🎬',
        'thank_you': '🙏',
        'questions': '❓',
        'contact': '📧',
        'default': '💡'
    }
    
    def __init__(self):
        """Initialize adapter"""
        self.generator = PremiumPPTGenerator()
    
    def _detect_slide_type(self, slide: SlideContent) -> str:
        """Detect slide type from title"""
        title_lower = slide.title.lower()
        
        # Check for keywords
        if any(word in title_lower for word in ['thank', 'thanks', 'gratitude']):
            return 'thank_you'
        elif any(word in title_lower for word in ['question', 'q&a', 'ask']):
            return 'questions'
        elif any(word in title_lower for word in ['contact', 'reach', 'email']):
            return 'contact'
        elif any(word in title_lower for word in ['conclusion', 'summary', 'recap']):
            return 'conclusion'
        elif any(word in title_lower for word in ['overview', 'agenda', 'outline']):
            return 'overview'
        elif any(word in title_lower for word in ['problem', 'challenge', 'issue']):
            return 'problem'
        elif any(word in title_lower for word in ['solution', 'answer', 'resolve']):
            return 'solution'
        elif any(word in title_lower for word in ['feature', 'capability', 'function']):
            return 'features'
        elif any(word in title_lower for word in ['benefit', 'advantage', 'value']):
            return 'benefits'
        elif any(word in title_lower for word in ['how', 'process', 'workflow']):
            return 'how_it_works'
        elif any(word in title_lower for word in ['architecture', 'structure', 'design']):
            return 'architecture'
        elif any(word in title_lower for word in ['technology', 'tech', 'stack']):
            return 'technology'
        elif any(word in title_lower for word in ['timeline', 'schedule', 'plan']):
            return 'timeline'
        elif any(word in title_lower for word in ['roadmap', 'future', 'vision']):
            return 'roadmap'
        elif any(word in title_lower for word in ['team', 'people', 'members']):
            return 'team'
        elif any(word in title_lower for word in ['pricing', 'price', 'cost']):
            return 'pricing'
        
        return 'default'
    
    def _get_icon_for_slide(self, slide: SlideContent) -> str:
        """Get appropriate icon for slide"""
        slide_type = self._detect_slide_type(slide)
        return self.SLIDE_ICONS.get(slide_type, self.SLIDE_ICONS['default'])
    
    def _should_use_columns(self, slide: SlideContent) -> Optional[str]:
        """Determine if slide should use column layout"""
        # Check if content suggest columns
        if len(slide.content) >= 6:
            return 'three_column'
        elif len(slide.content) >= 4:
            return 'two_column'
        
        # Check title for column indicators
        title_lower = slide.title.lower()
        if any(word in title_lower for word in ['vs', 'versus', 'comparison', 'compare']):
            return 'two_column'
        elif any(word in title_lower for word in ['three', '3', 'trio']):
            return 'three_column'
        
        return None
    
    def _split_into_columns(self, items: list, num_columns: int) -> list:
        """Split items into columns"""
        items_per_col = len(items) // num_columns
        remainder = len(items) % num_columns
        
        columns = []
        start = 0
        
        for i in range(num_columns):
            # Add one extra item to first 'remainder' columns
            col_size = items_per_col + (1 if i < remainder else 0)
            end = start + col_size
            columns.append(items[start:end])
            start = end
        
        return columns
    
    def create_presentation(self, structure: PresentationStructure,
                          color_scheme: str = 'indigo_slate',
                          emoji_intensity: int = 2,
                          output_path: Optional[str] = None) -> str:
        """
        Create premium presentation from AI-generated structure
        
        Args:
            structure: AI-generated presentation structure
            color_scheme: Color scheme (kept for compatibility)
            emoji_intensity: Emoji intensity (kept for compatibility)
            output_path: Output file path
            
        Returns:
            Path to created presentation
        """
        
        # Create title slide
        if structure.slides:
            first_slide = structure.slides[0]
            self.generator.create_title_slide(
                title=first_slide.title,
                subtitle=structure.subtitle or ("\n".join(first_slide.content[:3]) if first_slide.content else ""),
                tagline=first_slide.speaker_notes[:100] if first_slide.speaker_notes else ""
            )
        
        # Process remaining slides
        section_count = 0
        for idx, slide in enumerate(structure.slides[1:], 1):
            # Add section dividers every 4-5 slides
            if idx > 1 and idx % 5 == 0:
                section_count += 1
                self.generator.create_section_divider(
                    section_title=f"Part {section_count}",
                    subtitle="Continuing..."
                )
            
            # Determine layout
            column_layout = self._should_use_columns(slide)
            icon = self._get_icon_for_slide(slide)
            
            if slide.slide_type == 'thank_you' or 'thank' in slide.title.lower():
                # Thank you slide
                contact_info = slide.content if slide.content else None
                self.generator.create_thank_you_slide(
                    message=slide.title,
                    contact_info=contact_info
                )
            
            elif column_layout == 'three_column' and len(slide.content) >= 3:
                # Three column layout
                col_items = self._split_into_columns(slide.content, 3)
                columns = [
                    {'title': 'Topics', 'icon': '📂', 'items': col_items[0]},
                    {'title': 'Details', 'icon': '🛠️', 'items': col_items[1]},
                    {'title': 'Outcomes', 'icon': '✅', 'items': col_items[2]}
                ]
                self.generator.create_three_column_slide(
                    title=slide.title,
                    columns=columns
                )
            
            elif column_layout == 'two_column' and len(slide.content) >= 2:
                # Two column layout
                col_items = self._split_into_columns(slide.content, 2)
                left_col = {'title': 'Key Points', 'icon': '📋', 'items': col_items[0]}
                right_col = {'title': 'Details', 'icon': '💡', 'items': col_items[1]}
                self.generator.create_two_column_slide(
                    title=slide.title,
                    left_column=left_col,
                    right_column=right_col
                )
            
            else:
                # Standard content slide
                self.generator.create_content_slide(
                    title=slide.title,
                    content_items=slide.content if slide.content else ["No content"],
                    icon=icon
                )
        
        # Save presentation
        return self.generator.save(output_path)


# Convenience function for compatibility
def create_ppt_from_structure(structure: PresentationStructure,
                              output_path: str = None,
                              color_scheme: str = 'indigo_slate',
                              emoji_intensity: int = 2) -> str:
    """
    Create premium PPT from structure (compatible with existing code)
    """
    adapter = PremiumPPTAdapter()
    return adapter.create_presentation(
        structure=structure,
        color_scheme=color_scheme,
        emoji_intensity=emoji_intensity,
        output_path=output_path
    )
