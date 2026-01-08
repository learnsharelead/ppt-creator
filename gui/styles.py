"""
Styles and theming for the GUI
"""

class Styles:
    """GUI styling configuration"""
    
    # Color themes
    DARK_THEME = {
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
        'border': '#2D3748',
        'input_bg': '#1E293B',
        'button_primary': '#E94560',
        'button_secondary': '#0F3460',
        'sidebar_bg': '#16213E',
        'card_bg': '#1E293B'
    }
    
    LIGHT_THEME = {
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
        'border': '#E2E8F0',
        'input_bg': '#FFFFFF',
        'button_primary': '#5A67D8',
        'button_secondary': '#EDF2F7',
        'sidebar_bg': '#F7FAFC',
        'card_bg': '#FFFFFF'
    }
    
    # Font settings
    FONTS = {
        'heading': ('Segoe UI', 24, 'bold'),
        'subheading': ('Segoe UI', 18, 'bold'),
        'body': ('Segoe UI', 12),
        'body_bold': ('Segoe UI', 12, 'bold'),
        'small': ('Segoe UI', 10),
        'button': ('Segoe UI Semibold', 12),
        'input': ('Segoe UI', 11),
        'mono': ('Consolas', 11)
    }
    
    # Dimensions
    DIMENSIONS = {
        'sidebar_width': 250,
        'header_height': 60,
        'padding': 20,
        'card_padding': 15,
        'button_height': 40,
        'input_height': 36,
        'border_radius': 8
    }
    
    # Animation timings (ms)
    ANIMATIONS = {
        'fast': 150,
        'normal': 300,
        'slow': 500
    }
    
    @classmethod
    def get_theme(cls, theme_name: str = 'dark') -> dict:
        """Get theme colors"""
        return cls.DARK_THEME if theme_name == 'dark' else cls.LIGHT_THEME
    
    @classmethod
    def get_ctk_theme(cls, theme_name: str = 'dark') -> dict:
        """Get CustomTkinter compatible theme settings"""
        theme = cls.get_theme(theme_name)
        return {
            'fg_color': theme['bg_primary'],
            'text_color': theme['text_primary'],
            'button_color': theme['button_primary'],
            'button_hover_color': theme['accent_hover'],
            'entry_fg_color': theme['input_bg'],
            'border_color': theme['border']
        }
