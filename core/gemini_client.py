"""
Gemini AI Client for AI-Powered PowerPoint Generator
Handles all interactions with Google's Gemini API
"""
import os
import json
import re
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field


@dataclass
class SlideContent:
    """Data class for slide content"""
    title: str
    content: List[str]
    speaker_notes: str
    slide_type: str  # title, content, image, chart, summary
    suggestions: Dict[str, Any] = field(default_factory=dict)


@dataclass
class PresentationStructure:
    """Data class for presentation structure"""
    title: str
    subtitle: str
    slides: List[SlideContent]
    metadata: Dict[str, Any]


class GeminiClient:
    """Client for interacting with Google Gemini AI API"""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize Gemini client with API key"""
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')
        self.model = None
        self._initialized = False
        
        if self.api_key:
            self._initialize_model()
    
    def _initialize_model(self):
        """Initialize the Gemini model"""
        try:
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            
            self.generation_config = {
                "temperature": 0.7,
                "top_p": 0.95,
                "top_k": 40,
                "max_output_tokens": 8192,
            }
            
            # Primary model
            self.model = genai.GenerativeModel(
                model_name="gemini-2.0-flash",
                generation_config=self.generation_config
            )
            self._initialized = True
        except Exception as e:
            print(f"Error initializing Gemini model: {e}")
            self._initialized = False
    
    def set_api_key(self, api_key: str):
        """Set or update the API key"""
        self.api_key = api_key
        self._initialize_model()
        
    def _switch_model(self, model_name: str) -> bool:
        """Switch to a different model (fallback)"""
        try:
            import google.generativeai as genai
            print(f"🔄 Switching to fallback model: {model_name}")
            self.model = genai.GenerativeModel(
                model_name=model_name,
                generation_config=self.generation_config
            )
            return True
        except Exception as e:
            print(f"Failed to switch model: {e}")
            return False
    
    def is_ready(self) -> bool:
        """Check if the client is ready to make API calls"""
        return self._initialized and self.model is not None
    
    def generate_content(self, prompt: str) -> str:
        """Generate content synchronously with fallback and retries"""
        if not self.is_ready():
            raise ValueError("Gemini client not initialized. Please set API key.")
        
        # Models to try in order (Primary -> Fallback 1 -> Fallback 2... etc)
        # Prioritizing models from your available list
        models = [
            None,                   # Helper to retry current primary (gemini-2.0-flash)
            "gemini-2.5-flash",     # New High Performance
            "gemini-3-flash",       # Next Gen
            "gemini-1.5-flash",     # Standard Stable
            "gemini-1.5-pro",
            "gemini-pro"
        ]
        
        last_error = None
        
        for model_name in models:
            if model_name:
                if not self._switch_model(model_name):
                    continue
            
            try:
                # Attempt generation
                response = self.model.generate_content(prompt)
                return response.text
                
            except Exception as e:
                error_str = str(e)
                print(f"⚠️ API Error ({model_name or 'default'}): {error_str}")
                
                # Check for quota limits (429)
                if "429" in error_str or "Quota exceeded" in error_str:
                    last_error = e
                    continue # Try next model
                
                # If other error, just raise it? No, maybe transient.
                # But strict Fail for now unless quota.
                raise Exception(f"Error generating content: {e}")
                
        # If all failed
        raise Exception(f"All models failed. Last error: {last_error}")
    
    def _extract_json(self, response: str) -> Optional[Dict]:
        """Extract JSON from response text"""
        json_match = re.search(r'\{[\s\S]*\}', response)
        if json_match:
            return json.loads(json_match.group())
        return None
    
    def _parse_presentation_response(self, data: Dict) -> PresentationStructure:
        """Parse the JSON response into PresentationStructure"""
        slides = []
        for slide_data in data.get('slides', []):
            slide = SlideContent(
                title=slide_data.get('title', ''),
                content=slide_data.get('content', []),
                speaker_notes=slide_data.get('speaker_notes', ''),
                slide_type=slide_data.get('slide_type', 'content'),
                suggestions=slide_data.get('suggestions', {})
            )
            slides.append(slide)
        
        return PresentationStructure(
            title=data.get('title', ''),
            subtitle=data.get('subtitle', ''),
            slides=slides,
            metadata=data.get('metadata', {})
        )
    
    def generate_presentation(
        self,
        topic: str,
        style: str = "professional",
        num_slides: int = 10,
        audience: str = "general",
        tone: str = "informative",
        include_research: bool = True,
        emoji_level: str = "moderate"
    ) -> PresentationStructure:
        """Generate a complete presentation structure using Gemini AI"""
        research_note = "Include relevant statistics, facts, and current trends." if include_research else ""
        
        prompt = f'''Create a {style} presentation about "{topic}" for {audience}.
SLIDES: {num_slides}, TONE: {tone}

Each slide needs: title, 3-5 bullet points, speaker notes, slide_type (title/content/data/summary).
{research_note}

Return JSON:
{{"title":"Main Title","subtitle":"Subtitle","slides":[{{"title":"","content":[],"speaker_notes":"","slide_type":"","suggestions":{{"chart_type":"","image_description":""}}}}],"metadata":{{"topic":"","style":""}}}}'''
        
        try:
            response = self.generate_content(prompt)
            data = self._extract_json(response)
            if data:
                return self._parse_presentation_response(data)
            raise ValueError("Could not parse presentation structure")
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON: {e}")
    
    def enhance_prompt(self, basic_prompt: str, context: Dict = None) -> str:
        """Transform a basic prompt into a detailed, optimized prompt"""
        context = context or {}
        
        prompt = f'''Transform this basic prompt into a comprehensive presentation prompt:
"{basic_prompt}"
Audience: {context.get('audience', 'professional')}
Style: {context.get('style', 'professional')}
Slides: {context.get('num_slides', 10)}

Return only the enhanced prompt (150-300 words).'''
        
        try:
            return self.generate_content(prompt).strip()
        except Exception:
            return basic_prompt
    
    def research_topic(self, topic: str, depth: str = "moderate") -> Dict[str, Any]:
        """Research a topic and gather relevant information"""
        prompt = f'''Research "{topic}" ({depth} depth). Return JSON:
{{"executive_summary":"","key_facts":[],"statistics":[{{"stat":"","source":"","year":""}}],"trends":[],"expert_insights":[],"future_predictions":[],"key_terms":[{{"term":"","definition":""}}],"recommended_visuals":[]}}'''
        
        try:
            response = self.generate_content(prompt)
            return self._extract_json(response) or {"executive_summary": response}
        except Exception as e:
            return {"error": str(e)}
    
    def suggest_infographics(self, content: str) -> List[Dict[str, Any]]:
        """Analyze content and suggest appropriate infographics"""
        prompt = f'''Suggest visualizations for: {content[:500]}
Return JSON: {{"suggestions":[{{"type":"","title":"","description":"","priority":""}}]}}'''
        
        try:
            data = self._extract_json(self.generate_content(prompt))
            return data.get('suggestions', []) if data else []
        except Exception:
            return []
    
    def improve_slide_content(self, slide: SlideContent) -> SlideContent:
        """Improve existing slide content"""
        prompt = f'''Improve this slide:
Title: {slide.title}
Content: {slide.content}
Return JSON: {{"title":"","content":[],"speaker_notes":"","visual_suggestion":""}}'''
        
        try:
            data = self._extract_json(self.generate_content(prompt))
            if data:
                return SlideContent(
                    title=data.get('title', slide.title),
                    content=data.get('content', slide.content),
                    speaker_notes=data.get('speaker_notes', slide.speaker_notes),
                    slide_type=slide.slide_type,
                    suggestions={'visual': data.get('visual_suggestion', '')}
                )
        except Exception:
            pass
        return slide
    
    def generate_speaker_notes(self, title: str, content: List[str]) -> str:
        """Generate speaker notes for a slide"""
        bullets = '\n'.join(f'- {c}' for c in content)
        prompt = f'Write 3-5 sentence speaker notes for slide "{title}":\n{bullets}'
        try:
            return self.generate_content(prompt).strip()
        except Exception:
            return "Speaker notes not available."
    
    def analyze_presentation(self, pres: PresentationStructure) -> Dict[str, Any]:
        """Analyze presentation and provide suggestions"""
        slides_info = '\n'.join([f"Slide {i+1}: {s.title}" for i, s in enumerate(pres.slides)])
        prompt = f'Analyze presentation "{pres.title}" with {len(pres.slides)} slides:\n{slides_info}\nReturn JSON: {{"overall_score":1-10,"strengths":[],"weaknesses":[],"suggestions":[]}}'
        try:
            return self._extract_json(self.generate_content(prompt)) or {"overall_score": 7}
        except Exception:
            return {"error": "Analysis failed"}
