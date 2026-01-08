"""
AI Image Generator for PowerPoint Presentations
Generates custom images using Gemini's image generation capabilities
"""
import os
import base64
import requests
from pathlib import Path
from typing import Optional, List, Dict, Any
from dataclasses import dataclass
from datetime import datetime
import json


@dataclass
class GeneratedImage:
    """Data class for generated image"""
    prompt: str
    image_path: str
    width: int
    height: int
    style: str
    created_at: str


class ImageGenerator:
    """AI-powered image generator for presentations"""
    
    # Predefined styles for presentation images
    STYLES = {
        'professional': 'clean, corporate, minimalist, professional photography style',
        'creative': 'vibrant, artistic, creative, modern illustration style',
        'tech': 'futuristic, digital, technology, neon accents, dark background',
        'academic': 'educational, diagram-like, clear, informative illustration',
        'business': 'corporate, executive, polished, business photography',
        'minimalist': 'simple, clean, white space, minimal elements',
        'vibrant': 'colorful, energetic, dynamic, bold colors',
        'infographic': 'flat design, icons, data visualization style',
        'abstract': 'abstract art, geometric shapes, modern art style',
        '3d': '3D rendered, realistic lighting, depth, cinematic'
    }
    
    # Image size presets for presentations
    SIZES = {
        'slide_full': (1920, 1080),      # Full slide background
        'slide_half': (960, 1080),        # Half slide
        'slide_third': (640, 1080),       # Third of slide
        'icon_large': (512, 512),         # Large icon
        'icon_medium': (256, 256),        # Medium icon
        'icon_small': (128, 128),         # Small icon
        'thumbnail': (320, 180),          # Thumbnail
        'banner': (1920, 400),            # Banner image
    }
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the image generator"""
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')
        self.output_dir = Path(__file__).parent.parent / 'output' / 'images'
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self._initialized = False
        
        if self.api_key:
            self._initialize()
    
    def _initialize(self):
        """Initialize the Gemini model for image generation"""
        try:
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            
            # Use Gemini's image generation model
            self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
            self._initialized = True
        except Exception as e:
            print(f"Error initializing image generator: {e}")
            self._initialized = False
    
    def is_ready(self) -> bool:
        """Check if the generator is ready"""
        return self._initialized
    
    def generate_image_prompt(self, topic: str, slide_context: str = "", style: str = 'professional') -> str:
        """Generate an optimized image prompt for the given context"""
        style_desc = self.STYLES.get(style, self.STYLES['professional'])
        
        prompt = f"""Create a presentation-quality image for a slide about: {topic}

Context: {slide_context}

Style requirements:
- {style_desc}
- High resolution, crisp details
- Suitable for professional presentations
- No text or watermarks in the image
- Clean composition with clear focal point
- Appropriate for business/educational settings

Generate a visually striking image that enhances the presentation."""
        
        return prompt
    
    def generate_slide_image(
        self,
        topic: str,
        slide_context: str = "",
        style: str = 'professional',
        size: str = 'slide_full',
        save: bool = True
    ) -> Optional[GeneratedImage]:
        """Generate an image for a presentation slide"""
        
        if not self.is_ready():
            raise ValueError("Image generator not initialized. Please set API key.")
        
        try:
            # Generate optimized prompt
            prompt = self.generate_image_prompt(topic, slide_context, style)
            
            # Get size dimensions
            width, height = self.SIZES.get(size, self.SIZES['slide_full'])
            
            # Generate image using Gemini
            # Note: Using text generation to create detailed image descriptions
            # that can be used with external image generation APIs
            response = self.model.generate_content(f"""
Based on this image request, provide a detailed visual description that could be used to generate the perfect image:

{prompt}

Provide the description in a format suitable for an image generation AI, focusing on:
1. Main subject and composition
2. Colors and lighting
3. Style and mood
4. Background elements
5. Details and textures

Keep it concise but descriptive (under 200 words).
""")
            
            enhanced_prompt = response.text
            
            # For now, create a placeholder with the prompt info
            # In production, this would call an actual image generation API
            result = GeneratedImage(
                prompt=enhanced_prompt,
                image_path="",  # Would be set after actual generation
                width=width,
                height=height,
                style=style,
                created_at=datetime.now().isoformat()
            )
            
            return result
            
        except Exception as e:
            print(f"Error generating image: {e}")
            return None
    
    def generate_icon(
        self,
        concept: str,
        style: str = 'minimalist',
        color: str = '#667eea'
    ) -> Optional[GeneratedImage]:
        """Generate an icon for presentations"""
        
        prompt = f"""Create a simple, clean icon representing: {concept}

Style: {self.STYLES.get(style, 'minimal, flat design')}
Primary color: {color}
Requirements:
- Simple and recognizable at small sizes
- No text
- Clean lines and shapes
- Suitable for professional presentations
"""
        
        return self.generate_slide_image(
            topic=concept,
            slide_context=prompt,
            style=style,
            size='icon_large',
            save=True
        )
    
    def generate_background(
        self,
        theme: str = 'abstract',
        color_scheme: str = 'blue',
        style: str = 'professional'
    ) -> Optional[GeneratedImage]:
        """Generate a slide background image"""
        
        color_palettes = {
            'blue': 'deep blue, navy, cyan accents',
            'purple': 'purple, violet, magenta highlights',
            'green': 'emerald, teal, forest green',
            'orange': 'orange, coral, warm amber',
            'dark': 'dark gray, charcoal, subtle highlights',
            'light': 'soft white, light gray, subtle texture'
        }
        
        colors = color_palettes.get(color_scheme, color_palettes['blue'])
        
        prompt = f"""Create a professional presentation background.

Theme: {theme}
Colors: {colors}
Requirements:
- Subtle and non-distracting
- Professional appearance
- Works well with overlaid text
- Smooth gradients or subtle patterns
- High resolution suitable for 16:9 slides
"""
        
        return self.generate_slide_image(
            topic=f"{theme} background",
            slide_context=prompt,
            style=style,
            size='slide_full',
            save=True
        )
    
    def suggest_images_for_presentation(
        self,
        topic: str,
        num_slides: int = 10,
        style: str = 'professional'
    ) -> List[Dict[str, str]]:
        """Suggest images for each slide in a presentation"""
        
        if not self.is_ready():
            return []
        
        try:
            prompt = f"""For a {num_slides}-slide presentation about "{topic}", suggest an appropriate image for each slide.

For each slide, provide:
1. Slide title suggestion
2. Image description (what the image should show)
3. Image style recommendation

Format as JSON array:
[
    {{"slide": 1, "title": "...", "image_desc": "...", "style": "..."}},
    ...
]
"""
            
            response = self.model.generate_content(prompt)
            
            # Parse JSON from response
            import re
            json_match = re.search(r'\[[\s\S]*\]', response.text)
            if json_match:
                suggestions = json.loads(json_match.group())
                return suggestions
            
            return []
            
        except Exception as e:
            print(f"Error suggesting images: {e}")
            return []
    
    def get_stock_image_keywords(self, topic: str, context: str = "") -> List[str]:
        """Generate keywords for finding stock images"""
        
        if not self.is_ready():
            return [topic]
        
        try:
            prompt = f"""Generate 10 specific search keywords for finding stock photos related to:
Topic: {topic}
Context: {context}

Provide keywords that would find high-quality, professional images.
Return as a simple comma-separated list of keywords."""

            response = self.model.generate_content(prompt)
            keywords = [k.strip() for k in response.text.split(',')]
            return keywords[:10]
            
        except Exception as e:
            return [topic]


class ImagePlaceholder:
    """Generate placeholder images when AI generation is not available"""
    
    @staticmethod
    def create_gradient_background(
        width: int = 1920,
        height: int = 1080,
        color1: str = '#667eea',
        color2: str = '#764ba2',
        output_path: Optional[str] = None
    ) -> str:
        """Create a gradient background image using PIL"""
        try:
            from PIL import Image, ImageDraw
            
            # Parse colors
            def hex_to_rgb(hex_color):
                hex_color = hex_color.lstrip('#')
                return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
            
            c1 = hex_to_rgb(color1)
            c2 = hex_to_rgb(color2)
            
            # Create gradient
            img = Image.new('RGB', (width, height))
            draw = ImageDraw.Draw(img)
            
            for y in range(height):
                ratio = y / height
                r = int(c1[0] * (1 - ratio) + c2[0] * ratio)
                g = int(c1[1] * (1 - ratio) + c2[1] * ratio)
                b = int(c1[2] * (1 - ratio) + c2[2] * ratio)
                draw.line([(0, y), (width, y)], fill=(r, g, b))
            
            # Save
            if output_path is None:
                output_dir = Path(__file__).parent.parent / 'output' / 'images'
                output_dir.mkdir(parents=True, exist_ok=True)
                output_path = str(output_dir / f'gradient_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png')
            
            img.save(output_path)
            return output_path
            
        except ImportError:
            return ""
    
    @staticmethod
    def create_placeholder_icon(
        text: str = "?",
        size: int = 256,
        bg_color: str = '#667eea',
        text_color: str = '#ffffff',
        output_path: Optional[str] = None
    ) -> str:
        """Create a simple placeholder icon"""
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            # Parse color
            def hex_to_rgb(hex_color):
                hex_color = hex_color.lstrip('#')
                return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
            
            # Create circular icon
            img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            
            # Draw circle
            margin = 10
            draw.ellipse([margin, margin, size-margin, size-margin], 
                        fill=hex_to_rgb(bg_color))
            
            # Add text
            try:
                font = ImageFont.truetype("arial.ttf", size // 3)
            except:
                font = ImageFont.load_default()
            
            # Center text
            bbox = draw.textbbox((0, 0), text[0].upper(), font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            x = (size - text_width) // 2
            y = (size - text_height) // 2 - bbox[1]
            
            draw.text((x, y), text[0].upper(), fill=hex_to_rgb(text_color), font=font)
            
            # Save
            if output_path is None:
                output_dir = Path(__file__).parent.parent / 'output' / 'images'
                output_dir.mkdir(parents=True, exist_ok=True)
                output_path = str(output_dir / f'icon_{text[:10]}_{datetime.now().strftime("%H%M%S")}.png')
            
            img.save(output_path)
            return output_path
            
        except ImportError:
            return ""


# Convenience function
def get_image_generator(api_key: Optional[str] = None) -> ImageGenerator:
    """Get singleton image generator instance"""
    if not hasattr(get_image_generator, '_instance'):
        get_image_generator._instance = ImageGenerator(api_key)
    return get_image_generator._instance
