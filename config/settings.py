"""
Configuration settings for AI-Powered PowerPoint Generator
"""
import os
from pathlib import Path

# Application Info
APP_NAME = "AI PowerPoint Generator"
APP_VERSION = "1.0.0"
APP_AUTHOR = "PPT-Creator Team"

# Paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
TEMPLATES_DIR = BASE_DIR / "templates"
OUTPUT_DIR = BASE_DIR / "output"
ASSETS_DIR = BASE_DIR / "assets"
ICONS_DIR = ASSETS_DIR / "icons"
FONTS_DIR = ASSETS_DIR / "fonts"
DATABASE_PATH = DATA_DIR / "ppt_generator.db"

# Ensure directories exist
for dir_path in [DATA_DIR, TEMPLATES_DIR, OUTPUT_DIR, ASSETS_DIR, ICONS_DIR, FONTS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# Gemini AI Configuration
GEMINI_CONFIG = {
    'model': 'gemini-2.0-flash',
    'temperature': 0.7,
    'max_tokens': 8192,
    'top_p': 0.95,
    'top_k': 40
}

# Presentation Styles
PRESENTATION_STYLES = {
    'professional': {
        'name': 'Professional',
        'description': 'Clean, corporate look suitable for business presentations',
        'colors': ['#003366', '#0066CC', '#FFFFFF', '#F0F0F0'],
        'font_title': 'Calibri',
        'font_body': 'Calibri Light'
    },
    'creative': {
        'name': 'Creative',
        'description': 'Bold, vibrant design for creative presentations',
        'colors': ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFFFFF'],
        'font_title': 'Montserrat',
        'font_body': 'Open Sans'
    },
    'academic': {
        'name': 'Academic',
        'description': 'Traditional, scholarly style for educational content',
        'colors': ['#2C3E50', '#3498DB', '#ECF0F1', '#95A5A6'],
        'font_title': 'Georgia',
        'font_body': 'Times New Roman'
    },
    'business': {
        'name': 'Business',
        'description': 'Executive style for corporate meetings and pitches',
        'colors': ['#1A1A2E', '#16213E', '#0F3460', '#E94560'],
        'font_title': 'Arial Black',
        'font_body': 'Arial'
    },
    'minimalist': {
        'name': 'Minimalist',
        'description': 'Clean, simple design with focus on content',
        'colors': ['#2D3436', '#636E72', '#FFFFFF', '#DFE6E9'],
        'font_title': 'Helvetica',
        'font_body': 'Helvetica Light'
    },
    'tech': {
        'name': 'Tech/Startup',
        'description': 'Modern, innovative design for tech presentations',
        'colors': ['#6C5CE7', '#00CEC9', '#0984E3', '#FFFFFF'],
        'font_title': 'Roboto',
        'font_body': 'Roboto Light'
    },
    'vibrant': {
        'name': 'Vibrant',
        'description': 'Colorful, energetic design for engaging audiences',
        'colors': ['#FF9F43', '#EE5A24', '#A3CB38', '#1289A7'],
        'font_title': 'Poppins',
        'font_body': 'Lato'
    },
    'dark': {
        'name': 'Dark Mode',
        'description': 'Sleek dark theme for modern presentations',
        'colors': ['#1E272E', '#485460', '#D2DAE2', '#FF6B81'],
        'font_title': 'Inter',
        'font_body': 'Inter Light'
    },
    'premium_modern': {
        'name': 'Premium Modern',
        'description': 'High-end corporate design with dark header bars and split content layouts',
        'colors': ['#1E293B', '#F1F5F9', '#FFFFFF', '#475569'],
        'font_title': 'Segoe UI Semibold',
        'font_body': 'Segoe UI'
    }
}

# Color Themes
COLOR_THEMES = {
    'corporate_blue': {
        'name': 'Corporate Blue',
        'primary': '#003366',
        'secondary': '#0066CC',
        'accent': '#00A3E0',
        'background': '#FFFFFF',
        'text': '#2C3E50'
    },
    'executive_gray': {
        'name': 'Executive Gray',
        'primary': '#2C3E50',
        'secondary': '#7F8C8D',
        'accent': '#3498DB',
        'background': '#ECF0F1',
        'text': '#2C3E50'
    },
    'success_green': {
        'name': 'Success Green',
        'primary': '#27AE60',
        'secondary': '#229954',
        'accent': '#1ABC9C',
        'background': '#E8F8F5',
        'text': '#1E8449'
    },
    'innovation_purple': {
        'name': 'Innovation Purple',
        'primary': '#8E44AD',
        'secondary': '#9B59B6',
        'accent': '#E74C3C',
        'background': '#F4ECF7',
        'text': '#4A235A'
    },
    'indigo_slate': {
        'name': 'Indigo Slate (Premium)',
        'primary': '#1E293B',    # Dark Slate
        'secondary': '#F1F5F9',  # Light Slate
        'accent': '#475569',     # Medium Slate
        'background': '#FFFFFF', # White
        'text': '#1E293B',       # Dark Slate
    },
}

# Emoji Intensity Levels
EMOJI_INTENSITY = {
    'none': 0,
    'minimal': 1,
    'moderate': 2,
    'abundant': 3
}

# Default Settings
DEFAULT_SETTINGS = {
    'presentation_style': 'professional',
    'color_theme': 'corporate_blue',
    'emoji_intensity': 'moderate',
    'num_slides': 10,
    'include_research': True,
    'include_infographics': True,
    'speaker_notes': True,
    'auto_save': True
}

# Chart Types
CHART_TYPES = [
    'bar', 'horizontal_bar', 'line', 'pie', 'doughnut',
    'area', 'scatter', 'radar', 'waterfall', 'treemap'
]

# GUI Theme Colors
GUI_COLORS = {
    'dark': {
        'bg_primary': '#1A1A2E',
        'bg_secondary': '#16213E',
        'bg_tertiary': '#0F3460',
        'accent': '#E94560',
        'accent_hover': '#FF6B81',
        'text_primary': '#FFFFFF',
        'text_secondary': '#A0AEC0',
        'success': '#48BB78',
        'warning': '#ECC94B',
        'error': '#F56565',
        'border': '#2D3748'
    },
    'light': {
        'bg_primary': '#FFFFFF',
        'bg_secondary': '#F7FAFC',
        'bg_tertiary': '#EDF2F7',
        'accent': '#5A67D8',
        'accent_hover': '#7C3AED',
        'text_primary': '#1A202C',
        'text_secondary': '#718096',
        'success': '#38A169',
        'warning': '#D69E2E',
        'error': '#E53E3E',
        'border': '#E2E8F0'
    }
}
