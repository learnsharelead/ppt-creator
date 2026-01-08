"""
Web Pages Module for Streamlit Interface
"""
from .create_page import show_create_page
from .update_page import show_update_page
from .prompt_page import show_prompt_page
from .research_page import show_research_page
from .charts_page import show_charts_page
from .templates_page import show_templates_page
from .settings_page import show_settings_page
from .import_page import show_import_page
from .audio_page import show_audio_page
from .language_page import show_language_page

__all__ = [
    'show_create_page',
    'show_update_page',
    'show_prompt_page',
    'show_research_page',
    'show_charts_page',
    'show_templates_page',
    'show_settings_page',
    'show_import_page',
    'show_audio_page',
    'show_language_page',
]
