"""
Audio Narration Generator for Presentations
Generates AI voice narration for each slide
"""
import os
from pathlib import Path
from typing import Optional, List, Dict, Any
from dataclasses import dataclass
from datetime import datetime
import json


@dataclass
class NarrationSegment:
    """Represents a narration segment for a slide"""
    slide_index: int
    slide_title: str
    narration_text: str
    audio_path: Optional[str]
    duration_seconds: float


@dataclass
class PresentationNarration:
    """Complete narration for a presentation"""
    title: str
    segments: List[NarrationSegment]
    total_duration: float
    voice_settings: Dict[str, Any]


class NarrationGenerator:
    """Generates voice narration for presentations"""
    
    # Voice options (for TTS services)
    VOICES = {
        'professional_male': {
            'name': 'Professional Male',
            'pitch': 0,
            'speed': 1.0,
            'style': 'professional'
        },
        'professional_female': {
            'name': 'Professional Female', 
            'pitch': 0,
            'speed': 1.0,
            'style': 'professional'
        },
        'friendly_male': {
            'name': 'Friendly Male',
            'pitch': 1,
            'speed': 1.1,
            'style': 'casual'
        },
        'friendly_female': {
            'name': 'Friendly Female',
            'pitch': 1,
            'speed': 1.1,
            'style': 'casual'
        },
        'news_anchor': {
            'name': 'News Anchor',
            'pitch': -1,
            'speed': 0.95,
            'style': 'formal'
        },
        'educator': {
            'name': 'Educator',
            'pitch': 0,
            'speed': 0.9,
            'style': 'educational'
        }
    }
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize narration generator"""
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')
        self.model = None
        self._initialized = False
        self.output_dir = Path(__file__).parent.parent / 'output' / 'audio'
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        if self.api_key:
            self._initialize()
    
    def _initialize(self):
        """Initialize the Gemini model"""
        try:
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            
            self.model = genai.GenerativeModel('gemini-2.0-flash')
            self._initialized = True
        except Exception as e:
            print(f"Error initializing narration generator: {e}")
            self._initialized = False
    
    def is_ready(self) -> bool:
        """Check if ready"""
        return self._initialized
    
    def get_voices(self) -> Dict[str, Dict]:
        """Get available voice options"""
        return self.VOICES
    
    def generate_narration_script(
        self,
        slide_title: str,
        slide_content: List[str],
        speaker_notes: str = "",
        style: str = 'professional',
        duration_target: int = 30
    ) -> str:
        """Generate narration script for a slide"""
        
        if not self.is_ready():
            # Fallback: simple script generation
            return self._simple_script(slide_title, slide_content, speaker_notes)
        
        content_text = '\n'.join([f"• {point}" for point in slide_content])
        
        try:
            prompt = f"""Generate a natural, engaging narration script for a presentation slide.

Slide Title: {slide_title}

Slide Content:
{content_text}

Speaker Notes (for context): {speaker_notes if speaker_notes else 'None'}

Requirements:
- Duration: approximately {duration_target} seconds when spoken
- Style: {style} presentation
- Speak naturally, not just reading bullet points
- Add transitions and explanations
- Make it engaging and easy to follow
- Do NOT include any stage directions or "(pause)" markers

Provide ONLY the narration text that should be spoken."""

            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            return self._simple_script(slide_title, slide_content, speaker_notes)
    
    def _simple_script(
        self,
        title: str,
        content: List[str],
        notes: str = ""
    ) -> str:
        """Generate simple script without AI"""
        script = f"Now let's look at {title}. "
        
        for i, point in enumerate(content):
            if i == 0:
                script += f"First, {point.lower()}. "
            elif i == len(content) - 1:
                script += f"And finally, {point.lower()}. "
            else:
                script += f"Additionally, {point.lower()}. "
        
        return script
    
    def generate_full_narration_script(
        self,
        presentation_data: Dict[str, Any],
        voice_style: str = 'professional',
        include_transitions: bool = True
    ) -> List[NarrationSegment]:
        """Generate narration scripts for entire presentation"""
        
        segments = []
        slides = presentation_data.get('slides', [])
        title = presentation_data.get('title', 'Presentation')
        
        for idx, slide in enumerate(slides):
            slide_title = slide.get('title', f'Slide {idx + 1}')
            content = slide.get('content', [])
            notes = slide.get('speaker_notes', '')
            slide_type = slide.get('slide_type', 'content')
            
            # Adjust duration based on content length
            content_length = sum(len(str(c)) for c in content)
            duration_target = max(15, min(60, content_length // 10 + 20))
            
            if slide_type == 'title':
                # Title slide narration
                script = f"Welcome to {title}. {notes if notes else 'Lets begin our presentation.'}"
            elif slide_type == 'summary' or 'thank' in slide_title.lower():
                # Closing narration
                script = f"To conclude, {slide_title.lower()}. Thank you for your attention."
            else:
                # Regular content slide
                script = self.generate_narration_script(
                    slide_title, content, notes, voice_style, duration_target
                )
            
            # Add transition if enabled
            if include_transitions and idx > 0 and idx < len(slides) - 1:
                transitions = [
                    "Moving on to our next topic.",
                    "Let's continue with",
                    "Now, let's explore",
                    "Next, we'll discuss",
                ]
                script = f"{transitions[idx % len(transitions)]} {script}"
            
            # Estimate duration (average speaking rate: ~150 words per minute)
            word_count = len(script.split())
            duration = (word_count / 150) * 60
            
            segments.append(NarrationSegment(
                slide_index=idx,
                slide_title=slide_title,
                narration_text=script,
                audio_path=None,
                duration_seconds=duration
            ))
        
        return segments
    
    def generate_audio_gtts(
        self,
        text: str,
        output_path: str,
        lang: str = 'en'
    ) -> bool:
        """Generate audio using Google Text-to-Speech (free)"""
        try:
            from gtts import gTTS
            
            tts = gTTS(text=text, lang=lang, slow=False)
            tts.save(output_path)
            return True
            
        except ImportError:
            print("gTTS not installed. Install with: pip install gtts")
            return False
        except Exception as e:
            print(f"Error generating audio: {e}")
            return False
    
    def generate_audio_pyttsx3(
        self,
        text: str,
        output_path: str,
        voice_id: int = 0,
        rate: int = 150
    ) -> bool:
        """Generate audio using pyttsx3 (offline)"""
        try:
            import pyttsx3
            
            engine = pyttsx3.init()
            voices = engine.getProperty('voices')
            
            if voice_id < len(voices):
                engine.setProperty('voice', voices[voice_id].id)
            
            engine.setProperty('rate', rate)
            engine.save_to_file(text, output_path)
            engine.runAndWait()
            
            return True
            
        except ImportError:
            print("pyttsx3 not installed. Install with: pip install pyttsx3")
            return False
        except Exception as e:
            print(f"Error generating audio: {e}")
            return False
    
    def generate_presentation_audio(
        self,
        presentation_data: Dict[str, Any],
        output_dir: Optional[str] = None,
        voice_style: str = 'professional',
        tts_engine: str = 'gtts',
        language: str = 'en'
    ) -> PresentationNarration:
        """Generate audio narration for entire presentation"""
        
        output_dir = Path(output_dir) if output_dir else self.output_dir
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Generate scripts
        segments = self.generate_full_narration_script(
            presentation_data, voice_style, include_transitions=True
        )
        
        # Generate audio for each segment
        for segment in segments:
            audio_filename = f"slide_{segment.slide_index:02d}_{datetime.now().strftime('%H%M%S')}.mp3"
            audio_path = str(output_dir / audio_filename)
            
            if tts_engine == 'gtts':
                success = self.generate_audio_gtts(
                    segment.narration_text, audio_path, language
                )
            else:
                success = self.generate_audio_pyttsx3(
                    segment.narration_text, audio_path
                )
            
            if success:
                segment.audio_path = audio_path
        
        # Calculate total duration
        total_duration = sum(s.duration_seconds for s in segments)
        
        return PresentationNarration(
            title=presentation_data.get('title', 'Presentation'),
            segments=segments,
            total_duration=total_duration,
            voice_settings={
                'style': voice_style,
                'engine': tts_engine,
                'language': language
            }
        )
    
    def export_narration_script(
        self,
        segments: List[NarrationSegment],
        output_path: str
    ) -> str:
        """Export narration script to text file"""
        
        content = "# Presentation Narration Script\n\n"
        
        for segment in segments:
            content += f"## Slide {segment.slide_index + 1}: {segment.slide_title}\n"
            content += f"*Duration: {segment.duration_seconds:.1f} seconds*\n\n"
            content += f"{segment.narration_text}\n\n"
            content += "---\n\n"
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return output_path
    
    def create_timing_file(
        self,
        segments: List[NarrationSegment],
        output_path: str
    ) -> str:
        """Create a timing file for video synchronization"""
        
        timing_data = []
        current_time = 0
        
        for segment in segments:
            timing_data.append({
                'slide_index': segment.slide_index,
                'start_time': current_time,
                'end_time': current_time + segment.duration_seconds,
                'duration': segment.duration_seconds,
                'audio_file': segment.audio_path
            })
            current_time += segment.duration_seconds
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(timing_data, f, indent=2)
        
        return output_path


# Convenience function
def get_narration_generator(api_key: Optional[str] = None) -> NarrationGenerator:
    """Get singleton narration generator instance"""
    if not hasattr(get_narration_generator, '_instance'):
        get_narration_generator._instance = NarrationGenerator(api_key)
    return get_narration_generator._instance
