"""
Multi-Language Support for AI PowerPoint Generator
Enables presentation generation in 30+ languages
"""
import os
from typing import Optional, Dict, List, Any
from dataclasses import dataclass


@dataclass
class TranslationResult:
    """Data class for translation result"""
    original_text: str
    translated_text: str
    source_language: str
    target_language: str
    confidence: float


class LanguageManager:
    """Manages multi-language support for presentations"""
    
    # Supported languages with their codes and native names
    SUPPORTED_LANGUAGES = {
        'en': {'name': 'English', 'native': 'English', 'rtl': False},
        'es': {'name': 'Spanish', 'native': 'Español', 'rtl': False},
        'fr': {'name': 'French', 'native': 'Français', 'rtl': False},
        'de': {'name': 'German', 'native': 'Deutsch', 'rtl': False},
        'it': {'name': 'Italian', 'native': 'Italiano', 'rtl': False},
        'pt': {'name': 'Portuguese', 'native': 'Português', 'rtl': False},
        'nl': {'name': 'Dutch', 'native': 'Nederlands', 'rtl': False},
        'ru': {'name': 'Russian', 'native': 'Русский', 'rtl': False},
        'zh': {'name': 'Chinese (Simplified)', 'native': '简体中文', 'rtl': False},
        'zh-tw': {'name': 'Chinese (Traditional)', 'native': '繁體中文', 'rtl': False},
        'ja': {'name': 'Japanese', 'native': '日本語', 'rtl': False},
        'ko': {'name': 'Korean', 'native': '한국어', 'rtl': False},
        'ar': {'name': 'Arabic', 'native': 'العربية', 'rtl': True},
        'he': {'name': 'Hebrew', 'native': 'עברית', 'rtl': True},
        'hi': {'name': 'Hindi', 'native': 'हिन्दी', 'rtl': False},
        'bn': {'name': 'Bengali', 'native': 'বাংলা', 'rtl': False},
        'ta': {'name': 'Tamil', 'native': 'தமிழ்', 'rtl': False},
        'te': {'name': 'Telugu', 'native': 'తెలుగు', 'rtl': False},
        'mr': {'name': 'Marathi', 'native': 'मराठी', 'rtl': False},
        'gu': {'name': 'Gujarati', 'native': 'ગુજરાતી', 'rtl': False},
        'kn': {'name': 'Kannada', 'native': 'ಕನ್ನಡ', 'rtl': False},
        'ml': {'name': 'Malayalam', 'native': 'മലയാളം', 'rtl': False},
        'pa': {'name': 'Punjabi', 'native': 'ਪੰਜਾਬੀ', 'rtl': False},
        'th': {'name': 'Thai', 'native': 'ไทย', 'rtl': False},
        'vi': {'name': 'Vietnamese', 'native': 'Tiếng Việt', 'rtl': False},
        'id': {'name': 'Indonesian', 'native': 'Bahasa Indonesia', 'rtl': False},
        'ms': {'name': 'Malay', 'native': 'Bahasa Melayu', 'rtl': False},
        'tr': {'name': 'Turkish', 'native': 'Türkçe', 'rtl': False},
        'pl': {'name': 'Polish', 'native': 'Polski', 'rtl': False},
        'uk': {'name': 'Ukrainian', 'native': 'Українська', 'rtl': False},
        'cs': {'name': 'Czech', 'native': 'Čeština', 'rtl': False},
        'sv': {'name': 'Swedish', 'native': 'Svenska', 'rtl': False},
        'da': {'name': 'Danish', 'native': 'Dansk', 'rtl': False},
        'fi': {'name': 'Finnish', 'native': 'Suomi', 'rtl': False},
        'no': {'name': 'Norwegian', 'native': 'Norsk', 'rtl': False},
        'el': {'name': 'Greek', 'native': 'Ελληνικά', 'rtl': False},
        'ro': {'name': 'Romanian', 'native': 'Română', 'rtl': False},
        'hu': {'name': 'Hungarian', 'native': 'Magyar', 'rtl': False},
    }
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize language manager"""
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')
        self.model = None
        self._initialized = False
        self.default_language = 'en'
        
        if self.api_key:
            self._initialize()
    
    def _initialize(self):
        """Initialize the Gemini model for translation"""
        try:
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            
            self.model = genai.GenerativeModel('gemini-2.0-flash')
            self._initialized = True
        except Exception as e:
            print(f"Error initializing language manager: {e}")
            self._initialized = False
    
    def is_ready(self) -> bool:
        """Check if the manager is ready"""
        return self._initialized
    
    def get_languages(self) -> Dict[str, Dict]:
        """Get all supported languages"""
        return self.SUPPORTED_LANGUAGES
    
    def get_language_names(self) -> List[str]:
        """Get list of language names for UI dropdowns"""
        return [f"{info['name']} ({info['native']})" 
                for code, info in self.SUPPORTED_LANGUAGES.items()]
    
    def get_language_code(self, language_name: str) -> str:
        """Get language code from display name"""
        for code, info in self.SUPPORTED_LANGUAGES.items():
            if info['name'] in language_name or info['native'] in language_name:
                return code
        return 'en'
    
    def is_rtl(self, language_code: str) -> bool:
        """Check if language is right-to-left"""
        lang_info = self.SUPPORTED_LANGUAGES.get(language_code, {})
        return lang_info.get('rtl', False)
    
    def detect_language(self, text: str) -> str:
        """Detect the language of given text"""
        if not self.is_ready():
            return 'en'
        
        try:
            prompt = f"""Detect the language of the following text and return ONLY the ISO 639-1 language code (e.g., 'en', 'es', 'fr', 'de', etc.):

Text: {text[:500]}

Return only the 2-letter language code, nothing else."""

            response = self.model.generate_content(prompt)
            code = response.text.strip().lower()[:2]
            
            if code in self.SUPPORTED_LANGUAGES:
                return code
            return 'en'
            
        except Exception as e:
            return 'en'
    
    def translate_text(
        self,
        text: str,
        target_language: str,
        source_language: Optional[str] = None
    ) -> TranslationResult:
        """Translate text to target language"""
        
        if not self.is_ready():
            return TranslationResult(
                original_text=text,
                translated_text=text,
                source_language=source_language or 'en',
                target_language=target_language,
                confidence=0.0
            )
        
        # Get language names
        target_info = self.SUPPORTED_LANGUAGES.get(target_language, {'name': 'English'})
        source_info = self.SUPPORTED_LANGUAGES.get(source_language, {'name': 'auto-detected'})
        
        try:
            prompt = f"""Translate the following text to {target_info['name']}.

Original text:
{text}

Requirements:
- Maintain the same tone and style
- Keep any formatting indicators (like bullet points)
- Preserve any technical terms if appropriate
- Ensure natural, fluent translation

Provide ONLY the translated text, nothing else."""

            response = self.model.generate_content(prompt)
            translated = response.text.strip()
            
            return TranslationResult(
                original_text=text,
                translated_text=translated,
                source_language=source_language or self.detect_language(text),
                target_language=target_language,
                confidence=0.95
            )
            
        except Exception as e:
            return TranslationResult(
                original_text=text,
                translated_text=text,
                source_language=source_language or 'en',
                target_language=target_language,
                confidence=0.0
            )
    
    def translate_presentation_content(
        self,
        content: Dict[str, Any],
        target_language: str
    ) -> Dict[str, Any]:
        """Translate entire presentation content structure"""
        
        if not self.is_ready():
            return content
        
        translated = content.copy()
        
        # Translate title and subtitle
        if 'title' in translated:
            result = self.translate_text(translated['title'], target_language)
            translated['title'] = result.translated_text
        
        if 'subtitle' in translated:
            result = self.translate_text(translated['subtitle'], target_language)
            translated['subtitle'] = result.translated_text
        
        # Translate slides
        if 'slides' in translated:
            for slide in translated['slides']:
                if 'title' in slide:
                    result = self.translate_text(slide['title'], target_language)
                    slide['title'] = result.translated_text
                
                if 'content' in slide:
                    translated_content = []
                    for item in slide['content']:
                        result = self.translate_text(item, target_language)
                        translated_content.append(result.translated_text)
                    slide['content'] = translated_content
                
                if 'speaker_notes' in slide:
                    result = self.translate_text(slide['speaker_notes'], target_language)
                    slide['speaker_notes'] = result.translated_text
        
        return translated
    
    def generate_presentation_in_language(
        self,
        topic: str,
        language: str,
        style: str = 'professional',
        num_slides: int = 10
    ) -> Dict[str, Any]:
        """Generate a presentation directly in the target language"""
        
        if not self.is_ready():
            return {}
        
        lang_info = self.SUPPORTED_LANGUAGES.get(language, {'name': 'English'})
        
        try:
            prompt = f"""Create a complete {num_slides}-slide {style} presentation about "{topic}" in {lang_info['name']}.

The entire presentation should be written in {lang_info['name']}, including:
- Title slide
- All content
- Speaker notes

Return as JSON:
{{
    "title": "...",
    "subtitle": "...",
    "slides": [
        {{
            "title": "...",
            "content": ["point 1", "point 2", "point 3"],
            "speaker_notes": "...",
            "slide_type": "content"
        }}
    ],
    "metadata": {{
        "language": "{language}",
        "topic": "{topic}",
        "style": "{style}"
    }}
}}"""

            response = self.model.generate_content(prompt)
            
            # Extract JSON
            import re
            json_match = re.search(r'\{[\s\S]*\}', response.text)
            if json_match:
                import json
                return json.loads(json_match.group())
            
            return {}
            
        except Exception as e:
            print(f"Error generating multilingual presentation: {e}")
            return {}
    
    def get_font_recommendations(self, language: str) -> Dict[str, str]:
        """Get recommended fonts for a language"""
        
        # Font recommendations by language/script
        font_map = {
            # Latin-based languages
            'en': {'title': 'Calibri Light', 'body': 'Calibri'},
            'es': {'title': 'Calibri Light', 'body': 'Calibri'},
            'fr': {'title': 'Calibri Light', 'body': 'Calibri'},
            'de': {'title': 'Calibri Light', 'body': 'Calibri'},
            
            # CJK languages
            'zh': {'title': 'Microsoft YaHei', 'body': 'Microsoft YaHei'},
            'zh-tw': {'title': 'Microsoft JhengHei', 'body': 'Microsoft JhengHei'},
            'ja': {'title': 'Yu Gothic', 'body': 'Yu Gothic'},
            'ko': {'title': 'Malgun Gothic', 'body': 'Malgun Gothic'},
            
            # Arabic script
            'ar': {'title': 'Arabic Typesetting', 'body': 'Arabic Typesetting'},
            'he': {'title': 'David', 'body': 'David'},
            
            # Indic scripts
            'hi': {'title': 'Mangal', 'body': 'Mangal'},
            'bn': {'title': 'Vrinda', 'body': 'Vrinda'},
            'ta': {'title': 'Latha', 'body': 'Latha'},
            'te': {'title': 'Gautami', 'body': 'Gautami'},
            
            # Other scripts
            'th': {'title': 'Tahoma', 'body': 'Tahoma'},
            'ru': {'title': 'Calibri Light', 'body': 'Calibri'},
            'el': {'title': 'Calibri Light', 'body': 'Calibri'},
        }
        
        return font_map.get(language, {'title': 'Calibri Light', 'body': 'Calibri'})


# Convenience function
def get_language_manager(api_key: Optional[str] = None) -> LanguageManager:
    """Get singleton language manager instance"""
    if not hasattr(get_language_manager, '_instance'):
        get_language_manager._instance = LanguageManager(api_key)
    return get_language_manager._instance
