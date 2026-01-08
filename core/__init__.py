"""
Core package for AI-Powered PowerPoint Generator
"""
from .gemini_client import GeminiClient
from .ppt_generator import PPTGenerator
from .ppt_updater import PPTUpdater
from .prompt_engine import PromptEngine
from .research_assistant import ResearchAssistant
from .emoji_manager import EmojiManager
from .infographic_engine import InfographicEngine
from .premium_ppt_generator import PremiumPPTGenerator
from .premium_adapter import PremiumPPTAdapter

# New Features
from .image_generator import ImageGenerator
from .language_manager import LanguageManager
from .document_converter import DocumentConverter, URLToPresentation
from .narration_generator import NarrationGenerator

__all__ = [
    'GeminiClient',
    'PPTGenerator',
    'PPTUpdater',
    'PromptEngine',
    'ResearchAssistant',
    'EmojiManager',
    'InfographicEngine',
    'PremiumPPTGenerator',
    'PremiumPPTAdapter',
    'ImageGenerator',
    'LanguageManager',
    'DocumentConverter',
    'URLToPresentation',
    'NarrationGenerator',
]
