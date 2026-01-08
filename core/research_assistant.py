"""
AI Research Assistant for PowerPoint Generator
Gathers facts, statistics, trends, and research data using Gemini AI
"""
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from datetime import datetime
import json
from pathlib import Path


@dataclass
class ResearchReport:
    """Structured research report"""
    topic: str
    executive_summary: str
    key_facts: List[str]
    statistics: List[Dict[str, str]]
    trends: List[str]
    expert_insights: List[str]
    future_predictions: List[str]
    key_terms: List[Dict[str, str]]
    recommended_visuals: List[str]
    sources: List[str]
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            'topic': self.topic,
            'executive_summary': self.executive_summary,
            'key_facts': self.key_facts,
            'statistics': self.statistics,
            'trends': self.trends,
            'expert_insights': self.expert_insights,
            'future_predictions': self.future_predictions,
            'key_terms': self.key_terms,
            'recommended_visuals': self.recommended_visuals,
            'sources': self.sources,
            'timestamp': self.timestamp
        }
    
    def to_markdown(self) -> str:
        """Convert to markdown format"""
        md = f"# Research Report: {self.topic}\n\n"
        md += f"*Generated: {self.timestamp}*\n\n"
        
        md += "## Executive Summary\n"
        md += f"{self.executive_summary}\n\n"
        
        md += "## Key Facts\n"
        for fact in self.key_facts:
            md += f"- {fact}\n"
        md += "\n"
        
        if self.statistics:
            md += "## Statistics\n"
            for stat in self.statistics:
                md += f"- **{stat.get('stat', '')}** ({stat.get('source', 'N/A')}, {stat.get('year', 'N/A')})\n"
            md += "\n"
        
        md += "## Current Trends\n"
        for trend in self.trends:
            md += f"- {trend}\n"
        md += "\n"
        
        if self.expert_insights:
            md += "## Expert Insights\n"
            for insight in self.expert_insights:
                md += f"- {insight}\n"
            md += "\n"
        
        if self.future_predictions:
            md += "## Future Predictions\n"
            for pred in self.future_predictions:
                md += f"- {pred}\n"
            md += "\n"
        
        if self.key_terms:
            md += "## Key Terms\n"
            for term in self.key_terms:
                md += f"- **{term.get('term', '')}**: {term.get('definition', '')}\n"
            md += "\n"
        
        if self.sources:
            md += "## Sources\n"
            for source in self.sources:
                md += f"- {source}\n"
        
        return md


class ResearchAssistant:
    """AI-powered research assistant using Gemini"""
    
    def __init__(self, gemini_client=None):
        """Initialize research assistant"""
        self.gemini_client = gemini_client
        self._research_cache = {}
        self._load_cache()
    
    def _load_cache(self):
        """Load cached research from disk"""
        cache_dir = Path(__file__).parent.parent / 'data' / 'cache'
        cache_dir.mkdir(parents=True, exist_ok=True)
        
        cache_file = cache_dir / 'research_cache.json'
        if cache_file.exists():
            try:
                with open(cache_file, 'r') as f:
                    self._research_cache = json.load(f)
            except Exception:
                self._research_cache = {}
    
    def _save_cache(self):
        """Save research cache to disk"""
        cache_dir = Path(__file__).parent.parent / 'data' / 'cache'
        cache_dir.mkdir(parents=True, exist_ok=True)
        
        cache_file = cache_dir / 'research_cache.json'
        with open(cache_file, 'w') as f:
            json.dump(self._research_cache, f, indent=2)
    
    def set_gemini_client(self, client):
        """Set or update the Gemini client"""
        self.gemini_client = client
    
    def research_topic(
        self,
        topic: str,
        depth: str = "moderate",
        focus_areas: List[str] = None,
        use_cache: bool = True
    ) -> ResearchReport:
        """Conduct comprehensive research on a topic"""
        cache_key = f"{topic}_{depth}"
        
        # Check cache first
        if use_cache and cache_key in self._research_cache:
            cached = self._research_cache[cache_key]
            # Cache valid for 24 hours
            cache_time = datetime.fromisoformat(cached.get('timestamp', '2000-01-01'))
            if (datetime.now() - cache_time).days < 1:
                return self._dict_to_report(cached)
        
        # Conduct fresh research
        if self.gemini_client and self.gemini_client.is_ready():
            research_data = self.gemini_client.research_topic(topic, depth)
        else:
            # Fallback to placeholder data
            research_data = self._generate_placeholder_research(topic)
        
        # Create research report
        report = ResearchReport(
            topic=topic,
            executive_summary=research_data.get('executive_summary', ''),
            key_facts=research_data.get('key_facts', []),
            statistics=research_data.get('statistics', []),
            trends=research_data.get('trends', []),
            expert_insights=research_data.get('expert_insights', []),
            future_predictions=research_data.get('future_predictions', []),
            key_terms=research_data.get('key_terms', []),
            recommended_visuals=research_data.get('recommended_visuals', []),
            sources=research_data.get('sources_to_cite', [])
        )
        
        # Cache the result
        self._research_cache[cache_key] = report.to_dict()
        self._save_cache()
        
        return report
    
    def _dict_to_report(self, data: Dict) -> ResearchReport:
        """Convert dictionary to ResearchReport"""
        return ResearchReport(
            topic=data.get('topic', ''),
            executive_summary=data.get('executive_summary', ''),
            key_facts=data.get('key_facts', []),
            statistics=data.get('statistics', []),
            trends=data.get('trends', []),
            expert_insights=data.get('expert_insights', []),
            future_predictions=data.get('future_predictions', []),
            key_terms=data.get('key_terms', []),
            recommended_visuals=data.get('recommended_visuals', []),
            sources=data.get('sources', []),
            timestamp=data.get('timestamp', datetime.now().isoformat())
        )
    
    def _generate_placeholder_research(self, topic: str) -> Dict:
        """Generate placeholder research data when AI is unavailable"""
        return {
            'executive_summary': f'Research on {topic} reveals important insights and trends.',
            'key_facts': [
                f'{topic} is an important area of study',
                'Multiple factors influence this topic',
                'Research continues to evolve',
                'Practical applications are growing',
                'Future developments are expected'
            ],
            'statistics': [
                {'stat': 'Placeholder statistic', 'source': 'Research', 'year': '2024'}
            ],
            'trends': [
                'Growing interest in this area',
                'Technological advancements',
                'Increased adoption'
            ],
            'expert_insights': [
                'Experts emphasize importance of understanding fundamentals'
            ],
            'future_predictions': [
                'Continued growth expected',
                'New applications will emerge'
            ],
            'key_terms': [],
            'recommended_visuals': ['Bar chart', 'Timeline', 'Comparison table'],
            'sources_to_cite': ['Industry research', 'Academic papers']
        }
    
    def quick_facts(self, topic: str, count: int = 5) -> List[str]:
        """Get quick facts about a topic"""
        report = self.research_topic(topic, depth="light")
        return report.key_facts[:count]
    
    def get_statistics(self, topic: str) -> List[Dict[str, str]]:
        """Get statistics for a topic"""
        report = self.research_topic(topic, depth="moderate")
        return report.statistics
    
    def get_trends(self, topic: str) -> List[str]:
        """Get current trends for a topic"""
        report = self.research_topic(topic, depth="moderate")
        return report.trends
    
    def export_research(
        self,
        report: ResearchReport,
        format: str = "markdown",
        output_path: Optional[str] = None
    ) -> str:
        """Export research report to file"""
        if format == "markdown":
            content = report.to_markdown()
            ext = ".md"
        elif format == "json":
            content = json.dumps(report.to_dict(), indent=2)
            ext = ".json"
        else:
            content = str(report.to_dict())
            ext = ".txt"
        
        if output_path is None:
            output_dir = Path(__file__).parent.parent / 'output' / 'research'
            output_dir.mkdir(parents=True, exist_ok=True)
            safe_topic = "".join(c for c in report.topic if c.isalnum() or c in ' -_').strip()[:50]
            output_path = str(output_dir / f"{safe_topic}_research{ext}")
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return output_path
    
    def clear_cache(self, topic: str = None):
        """Clear research cache"""
        if topic:
            keys_to_remove = [k for k in self._research_cache if topic.lower() in k.lower()]
            for key in keys_to_remove:
                del self._research_cache[key]
        else:
            self._research_cache = {}
        self._save_cache()
    
    def get_cached_topics(self) -> List[str]:
        """Get list of cached research topics"""
        return list(self._research_cache.keys())
