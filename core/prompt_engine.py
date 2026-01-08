"""
Prompt Engineering Engine for AI-Powered PowerPoint Generator
Transforms basic prompts into comprehensive, optimized prompts
"""
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import json
from pathlib import Path


@dataclass
class PromptTemplate:
    """Template for prompt engineering"""
    name: str
    category: str
    template: str
    variables: List[str]
    description: str


class PromptEngine:
    """
    Advanced prompt engineering system for optimizing AI inputs
    """
    
    # Prompt templates for different presentation types
    TEMPLATES = {
        'business_pitch': {
            'name': 'Business Pitch',
            'category': 'Business',
            'template': '''Create a compelling {style} investor pitch deck about {topic}.

TARGET AUDIENCE: {audience}
PRESENTATION LENGTH: {num_slides} slides
TONE: Professional, confident, and persuasive

STRUCTURE REQUIREMENTS:
1. Opening Hook - Capture attention with a compelling problem statement
2. Problem Definition - Clear articulation of the market pain point
3. Solution Overview - Your unique value proposition
4. Market Opportunity - TAM, SAM, SOM with supporting data
5. Business Model - How you make money
6. Traction & Metrics - Key performance indicators
7. Competitive Landscape - Your differentiation
8. Team - Key personnel and their expertise
9. Financial Projections - Revenue forecasts and key assumptions
10. The Ask - Funding requirements and use of funds

CONTENT GUIDELINES:
- Include specific statistics and data points
- Use power words that convey confidence and growth
- Balance vision with concrete evidence
- Highlight unique competitive advantages
- Show clear path to profitability

VISUAL RECOMMENDATIONS:
- Use charts for financial data and growth metrics
- Include timeline for milestones
- Add comparison tables for competitive analysis''',
            'variables': ['topic', 'style', 'audience', 'num_slides'],
            'description': 'Perfect for startup pitches and investor presentations'
        },
        
        'educational': {
            'name': 'Educational Lecture',
            'category': 'Education',
            'template': '''Create an engaging educational presentation about {topic}.

TARGET AUDIENCE: {audience}
PRESENTATION LENGTH: {num_slides} slides
LEARNING OBJECTIVES: Help audience understand key concepts thoroughly

PEDAGOGICAL STRUCTURE:
1. Learning Objectives - What students will know after this
2. Introduction & Hook - Why this topic matters
3. Background/Context - Foundation knowledge needed
4. Core Concepts - Main ideas broken into digestible parts
5. Examples & Applications - Real-world relevance
6. Visual Demonstrations - Diagrams, charts, illustrations
7. Interactive Elements - Questions, activities
8. Common Misconceptions - What to avoid
9. Summary & Review - Key takeaways
10. Assessment/Next Steps - How to apply learning

TEACHING GUIDELINES:
- Use simple language, define technical terms
- Build concepts progressively (scaffolding)
- Include relatable examples and analogies
- Add "Check Your Understanding" points
- Provide mnemonics where helpful

ENGAGEMENT ELEMENTS:
- Opening question to spark curiosity
- Relevant stories or case studies
- Visual metaphors and diagrams
- Practice problems or discussion points''',
            'variables': ['topic', 'audience', 'num_slides'],
            'description': 'Ideal for teachers, trainers, and educational content'
        },
        
        'sales_presentation': {
            'name': 'Sales Presentation',
            'category': 'Sales',
            'template': '''Create a persuasive sales presentation about {topic}.

TARGET AUDIENCE: {audience}
PRESENTATION LENGTH: {num_slides} slides
GOAL: Convert prospects into customers

SALES STRUCTURE:
1. Attention Grabber - Hook with a bold statement or question
2. Problem Agitation - Paint the pain of the current situation
3. Solution Introduction - Present your offering
4. Features & Benefits - What it does AND why it matters
5. Social Proof - Testimonials, case studies, logos
6. Competitive Edge - Why choose you over alternatives
7. Pricing & Value - Investment vs. return
8. Objection Handling - Address common concerns
9. Call to Action - Clear next steps
10. Contact & Follow-up - How to proceed

PERSUASION TECHNIQUES:
- Use "you" language (customer-centric)
- Include specific ROI calculations
- Show before/after scenarios
- Reference industry statistics
- Create urgency without pressure

TRUST BUILDERS:
- Customer logos and testimonials
- Performance metrics and results
- Warranties, guarantees, support
- Awards and certifications''',
            'variables': ['topic', 'audience', 'num_slides'],
            'description': 'For sales teams and product demonstrations'
        },
        
        'technical': {
            'name': 'Technical Presentation',
            'category': 'Technology',
            'template': '''Create a comprehensive technical presentation about {topic}.

TARGET AUDIENCE: {audience}
PRESENTATION LENGTH: {num_slides} slides
TECHNICAL DEPTH: Detailed enough for practitioners

TECHNICAL STRUCTURE:
1. Executive Summary - High-level overview for all audiences
2. Problem Statement - Technical challenge being addressed
3. Architecture Overview - System design and components
4. Technical Deep Dive - Implementation details
5. Code Examples/Demos - Practical illustrations
6. Performance Metrics - Benchmarks and measurements
7. Security Considerations - Relevant security aspects
8. Scalability & Reliability - How it handles growth
9. Integration Points - How it connects with other systems
10. Roadmap & Future - Planned enhancements

TECHNICAL GUIDELINES:
- Include diagrams (architecture, flow, sequence)
- Show code snippets where relevant
- Provide benchmark comparisons
- Reference industry standards
- Balance depth with accessibility

DOCUMENTATION ELEMENTS:
- API references or interfaces
- Configuration examples
- Deployment considerations
- Troubleshooting tips''',
            'variables': ['topic', 'audience', 'num_slides'],
            'description': 'For developers, engineers, and technical teams'
        },
        
        'workshop': {
            'name': 'Workshop/Training',
            'category': 'Training',
            'template': '''Create an interactive workshop presentation about {topic}.

TARGET AUDIENCE: {audience}
PRESENTATION LENGTH: {num_slides} slides
FORMAT: Hands-on, participatory learning

WORKSHOP STRUCTURE:
1. Welcome & Icebreaker - Build rapport and energy
2. Workshop Objectives - What we'll accomplish together
3. Pre-Assessment - Gauge current knowledge
4. Concept Introduction - Foundational knowledge
5. Demonstration - Show the process/technique
6. Guided Practice - Step-by-step with support
7. Independent Practice - Hands-on activity
8. Group Discussion - Share insights and questions
9. Key Takeaways - Summarize learnings
10. Action Planning - Apply after the workshop

ENGAGEMENT ELEMENTS:
- Breakout activities
- Discussion questions
- Hands-on exercises
- Reflection prompts
- Pair/share moments

FACILITATION NOTES:
- Time allocations for each section
- Materials/tools needed
- Backup activities if time allows
- Accessibility considerations''',
            'variables': ['topic', 'audience', 'num_slides'],
            'description': 'For training sessions and interactive workshops'
        },
        
        'report': {
            'name': 'Report/Analysis',
            'category': 'Business',
            'template': '''Create a comprehensive analytical report presentation about {topic}.

TARGET AUDIENCE: {audience}
PRESENTATION LENGTH: {num_slides} slides
PURPOSE: Inform decision-makers with data-driven insights

REPORT STRUCTURE:
1. Executive Summary - Key findings at a glance
2. Methodology - How data was gathered and analyzed
3. Current State Analysis - Where we are now
4. Key Findings - Major discoveries and insights
5. Data Visualization - Charts and graphs of key metrics
6. Trend Analysis - Patterns and trajectories
7. Comparative Analysis - Benchmarks and comparisons
8. Implications - What this means for the organization
9. Recommendations - Suggested actions based on findings
10. Next Steps - Proposed follow-up and timeline

DATA PRESENTATION:
- Use appropriate chart types for each data type
- Highlight significant trends and outliers
- Provide context for all numbers
- Include confidence levels where relevant
- Show year-over-year or period comparisons

CREDIBILITY ELEMENTS:
- Source citations for all data
- Methodology transparency
- Limitation acknowledgments
- Peer review status if applicable''',
            'variables': ['topic', 'audience', 'num_slides'],
            'description': 'For data-driven reports and analysis presentations'
        }
    }
    
    def __init__(self):
        """Initialize the prompt engine"""
        self.custom_templates = {}
        self._load_saved_templates()
    
    def _load_saved_templates(self):
        """Load saved custom templates from disk"""
        templates_dir = Path(__file__).parent.parent / 'data' / 'templates'
        templates_dir.mkdir(parents=True, exist_ok=True)
        
        templates_file = templates_dir / 'custom_prompts.json'
        if templates_file.exists():
            try:
                with open(templates_file, 'r') as f:
                    self.custom_templates = json.load(f)
            except Exception:
                self.custom_templates = {}
    
    def _save_templates(self):
        """Save custom templates to disk"""
        templates_dir = Path(__file__).parent.parent / 'data' / 'templates'
        templates_dir.mkdir(parents=True, exist_ok=True)
        
        templates_file = templates_dir / 'custom_prompts.json'
        with open(templates_file, 'w') as f:
            json.dump(self.custom_templates, f, indent=2)
    
    def enhance_basic_prompt(
        self,
        basic_prompt: str,
        template_type: str = None,
        context: Dict[str, Any] = None
    ) -> str:
        """
        Transform a basic prompt into a comprehensive, detailed prompt
        """
        context = context or {}
        
        # Default context values
        defaults = {
            'topic': basic_prompt,
            'style': context.get('style', 'professional'),
            'audience': context.get('audience', 'general professional audience'),
            'num_slides': context.get('num_slides', 10),
            'tone': context.get('tone', 'informative and engaging'),
            'emoji_level': context.get('emoji_level', 'moderate')
        }
        
        # If a template type is specified, use that template
        if template_type and template_type in self.TEMPLATES:
            template_data = self.TEMPLATES[template_type]
            enhanced = template_data['template'].format(**defaults)
        else:
            # Create a general enhancement
            enhanced = self._create_general_enhancement(basic_prompt, defaults)
        
        return enhanced
    
    def _create_general_enhancement(self, basic_prompt: str, context: Dict) -> str:
        """Create a general prompt enhancement"""
        return f'''Create a comprehensive {context['style']} presentation about: {basic_prompt}

TARGET AUDIENCE: {context['audience']}
NUMBER OF SLIDES: {context['num_slides']}
TONE: {context['tone']}

PRESENTATION STRUCTURE:
1. Title Slide - Compelling title with subtitle
2. Agenda/Overview - What will be covered
3. Introduction - Context and importance
4. Main Content (multiple slides) - Core information and insights
5. Supporting Data - Statistics, facts, and evidence
6. Examples/Case Studies - Real-world applications
7. Key Insights - Important takeaways
8. Summary - Recap of main points
9. Call to Action - What the audience should do next
10. Thank You/Q&A - Closing and contact information

CONTENT REQUIREMENTS:
- Include relevant statistics and data points
- Provide concrete examples and illustrations
- Use clear, concise language appropriate for the audience
- Balance information density with readability
- Include speaker notes for each slide

VISUAL RECOMMENDATIONS:
- Suggest appropriate charts/graphs where data is present
- Recommend image types that would enhance understanding
- Consider infographic opportunities for complex information

ENGAGEMENT ELEMENTS:
- Opening hook to capture attention
- Questions or interactive elements
- Memorable closing statement

Emoji usage level: {context['emoji_level']}'''
    
    def get_template_categories(self) -> List[str]:
        """Get all available template categories"""
        categories = set()
        for template in self.TEMPLATES.values():
            categories.add(template['category'])
        return sorted(list(categories))
    
    def get_templates_by_category(self, category: str) -> List[Dict]:
        """Get all templates in a specific category"""
        return [
            {'key': key, **template}
            for key, template in self.TEMPLATES.items()
            if template['category'] == category
        ]
    
    def get_templates(self) -> Dict[str, Dict]:
        """Get all available templates"""
        return {**self.TEMPLATES, **self.custom_templates}
    
    def add_custom_template(
        self,
        name: str,
        category: str,
        template: str,
        variables: List[str],
        description: str
    ):
        """Add a custom prompt template"""
        key = name.lower().replace(' ', '_')
        self.custom_templates[key] = {
            'name': name,
            'category': category,
            'template': template,
            'variables': variables,
            'description': description
        }
        self._save_templates()
    
    def remove_custom_template(self, key: str):
        """Remove a custom template"""
        if key in self.custom_templates:
            del self.custom_templates[key]
            self._save_templates()
    
    def preview_enhancement(
        self,
        basic_prompt: str,
        template_type: str = None,
        context: Dict = None
    ) -> Dict[str, str]:
        """Preview the before/after of prompt enhancement"""
        enhanced = self.enhance_basic_prompt(basic_prompt, template_type, context)
        
        return {
            'original': basic_prompt,
            'enhanced': enhanced,
            'template_used': template_type or 'general',
            'word_count_original': len(basic_prompt.split()),
            'word_count_enhanced': len(enhanced.split())
        }
    
    def suggest_template(self, topic: str) -> str:
        """Suggest the best template based on the topic"""
        topic_lower = topic.lower()
        
        # Keyword-based template suggestion
        if any(word in topic_lower for word in ['pitch', 'investor', 'funding', 'startup']):
            return 'business_pitch'
        elif any(word in topic_lower for word in ['teach', 'learn', 'education', 'course', 'lesson']):
            return 'educational'
        elif any(word in topic_lower for word in ['sell', 'product', 'customer', 'demo']):
            return 'sales_presentation'
        elif any(word in topic_lower for word in ['technical', 'api', 'code', 'architecture', 'system']):
            return 'technical'
        elif any(word in topic_lower for word in ['workshop', 'training', 'hands-on', 'practice']):
            return 'workshop'
        elif any(word in topic_lower for word in ['report', 'analysis', 'data', 'findings', 'research']):
            return 'report'
        
        return None  # Use general enhancement

    def build_prompt(self, template_name: str, **kwargs) -> str:
        """Build a prompt from template and arguments (adapter for web UI)"""
        # Extract topic as the basic prompt
        topic = kwargs.get('topic', '')
        
        # Use enhance_basic_prompt
        return self.enhance_basic_prompt(
            basic_prompt=topic,
            template_type=template_name,
            context=kwargs
        )


# Convenience function
def enhance_prompt(basic_prompt: str, template_type: str = None, context: Dict = None) -> str:
    """Quick enhancement of a basic prompt"""
    engine = PromptEngine()
    return engine.enhance_basic_prompt(basic_prompt, template_type, context)
