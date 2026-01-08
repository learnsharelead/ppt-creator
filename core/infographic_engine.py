"""
Infographic Engine for PowerPoint Generator
Creates charts, graphs, and data visualizations using matplotlib
"""
import io
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from pathlib import Path
import tempfile

import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np


@dataclass
class ChartConfig:
    """Configuration for chart generation"""
    chart_type: str
    title: str
    data: Dict[str, Any]
    colors: List[str] = None
    size: Tuple[int, int] = (10, 6)
    style: str = 'modern'


class InfographicEngine:
    """Generate professional charts and infographics"""
    
    # Color palettes
    COLOR_PALETTES = {
        'corporate': ['#003366', '#0066CC', '#00A3E0', '#66CCFF', '#99DDFF'],
        'vibrant': ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8'],
        'professional': ['#2C3E50', '#3498DB', '#1ABC9C', '#9B59B6', '#F39C12'],
        'dark': ['#6C5CE7', '#00CEC9', '#FD79A8', '#FDCB6E', '#74B9FF'],
        'earth': ['#8D6E63', '#A1887F', '#BCAAA4', '#D7CCC8', '#EFEBE9'],
        'success': ['#27AE60', '#2ECC71', '#58D68D', '#82E0AA', '#ABEBC6']
    }
    
    CHART_STYLES = {
        'modern': {
            'font.family': 'sans-serif',
            'font.size': 12,
            'axes.spines.top': False,
            'axes.spines.right': False,
            'axes.grid': True,
            'grid.alpha': 0.3
        },
        'classic': {
            'font.family': 'serif',
            'font.size': 11,
            'axes.spines.top': True,
            'axes.spines.right': True,
            'axes.grid': False
        },
        'minimal': {
            'font.family': 'sans-serif',
            'font.size': 10,
            'axes.spines.top': False,
            'axes.spines.right': False,
            'axes.spines.left': False,
            'axes.spines.bottom': False,
            'axes.grid': False
        }
    }
    
    def __init__(self, default_palette: str = 'corporate'):
        """Initialize the infographic engine"""
        self.default_palette = default_palette
        self._temp_dir = Path(tempfile.gettempdir()) / 'ppt_charts'
        self._temp_dir.mkdir(exist_ok=True)
    
    def _get_colors(self, palette: str = None, count: int = 5) -> List[str]:
        """Get colors from a palette"""
        palette = palette or self.default_palette
        colors = self.COLOR_PALETTES.get(palette, self.COLOR_PALETTES['corporate'])
        
        # Extend colors if needed
        while len(colors) < count:
            colors = colors + colors
        
        return colors[:count]
    
    def _apply_style(self, style: str = 'modern'):
        """Apply a chart style"""
        style_config = self.CHART_STYLES.get(style, self.CHART_STYLES['modern'])
        plt.rcParams.update(style_config)
    
    def create_bar_chart(
        self,
        labels: List[str],
        values: List[float],
        title: str = '',
        xlabel: str = '',
        ylabel: str = '',
        palette: str = None,
        horizontal: bool = False,
        output_path: str = None
    ) -> str:
        """Create a bar chart"""
        colors = self._get_colors(palette, len(labels))
        self._apply_style()
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        if horizontal:
            bars = ax.barh(labels, values, color=colors)
            ax.set_xlabel(ylabel or 'Value')
            ax.set_ylabel(xlabel or 'Category')
        else:
            bars = ax.bar(labels, values, color=colors)
            ax.set_xlabel(xlabel or 'Category')
            ax.set_ylabel(ylabel or 'Value')
        
        if title:
            ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        # Add value labels
        for bar, val in zip(bars, values):
            if horizontal:
                ax.text(bar.get_width() + 0.01 * max(values), bar.get_y() + bar.get_height()/2,
                       f'{val:.1f}', va='center', fontsize=10)
            else:
                ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01 * max(values),
                       f'{val:.1f}', ha='center', fontsize=10)
        
        plt.tight_layout()
        
        return self._save_chart(fig, output_path, 'bar_chart')
    
    def create_pie_chart(
        self,
        labels: List[str],
        values: List[float],
        title: str = '',
        palette: str = None,
        donut: bool = False,
        output_path: str = None
    ) -> str:
        """Create a pie or donut chart"""
        colors = self._get_colors(palette, len(labels))
        self._apply_style()
        
        fig, ax = plt.subplots(figsize=(10, 8))
        
        wedges, texts, autotexts = ax.pie(
            values,
            labels=labels,
            colors=colors,
            autopct='%1.1f%%',
            startangle=90,
            pctdistance=0.75 if donut else 0.6
        )
        
        if donut:
            centre_circle = plt.Circle((0, 0), 0.50, fc='white')
            fig.gca().add_artist(centre_circle)
        
        if title:
            ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        ax.axis('equal')
        plt.tight_layout()
        
        return self._save_chart(fig, output_path, 'pie_chart')
    
    def create_line_chart(
        self,
        x_data: List[Any],
        y_series: Dict[str, List[float]],
        title: str = '',
        xlabel: str = '',
        ylabel: str = '',
        palette: str = None,
        output_path: str = None
    ) -> str:
        """Create a line chart with multiple series"""
        colors = self._get_colors(palette, len(y_series))
        self._apply_style()
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        for (name, values), color in zip(y_series.items(), colors):
            ax.plot(x_data, values, marker='o', color=color, linewidth=2,
                   markersize=6, label=name)
        
        if title:
            ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        
        if len(y_series) > 1:
            ax.legend(loc='best')
        
        plt.tight_layout()
        
        return self._save_chart(fig, output_path, 'line_chart')
    
    def create_comparison_chart(
        self,
        categories: List[str],
        group_data: Dict[str, List[float]],
        title: str = '',
        palette: str = None,
        output_path: str = None
    ) -> str:
        """Create a grouped bar chart for comparison"""
        colors = self._get_colors(palette, len(group_data))
        self._apply_style()
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        x = np.arange(len(categories))
        width = 0.8 / len(group_data)
        
        for i, (name, values) in enumerate(group_data.items()):
            offset = width * (i - len(group_data) / 2 + 0.5)
            bars = ax.bar(x + offset, values, width, label=name, color=colors[i])
        
        ax.set_xlabel('Category')
        ax.set_ylabel('Value')
        ax.set_xticks(x)
        ax.set_xticklabels(categories)
        ax.legend()
        
        if title:
            ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        return self._save_chart(fig, output_path, 'comparison_chart')
    
    def create_timeline(
        self,
        events: List[Dict[str, str]],
        title: str = '',
        palette: str = None,
        output_path: str = None
    ) -> str:
        """Create a timeline visualization"""
        colors = self._get_colors(palette, len(events))
        
        fig, ax = plt.subplots(figsize=(14, 4))
        
        # Draw timeline line
        ax.plot([0, len(events) + 1], [0, 0], 'k-', linewidth=2)
        
        for i, event in enumerate(events, 1):
            # Alternate above/below
            y_pos = 0.5 if i % 2 == 0 else -0.5
            
            # Draw marker
            ax.plot(i, 0, 'o', color=colors[i-1], markersize=15)
            
            # Draw connecting line
            ax.plot([i, i], [0, y_pos * 0.8], '-', color=colors[i-1], linewidth=2)
            
            # Add text
            ax.text(i, y_pos, event.get('title', ''), ha='center', va='center' if y_pos > 0 else 'top',
                   fontsize=10, fontweight='bold')
            ax.text(i, y_pos + (0.15 if y_pos > 0 else -0.15), event.get('date', ''),
                   ha='center', va='bottom' if y_pos > 0 else 'top', fontsize=9, color='gray')
        
        ax.set_xlim(0, len(events) + 1)
        ax.set_ylim(-1, 1)
        ax.axis('off')
        
        if title:
            ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        return self._save_chart(fig, output_path, 'timeline')
    
    def create_progress_chart(
        self,
        labels: List[str],
        completed: List[float],
        total: List[float] = None,
        title: str = '',
        palette: str = None,
        output_path: str = None
    ) -> str:
        """Create a progress/completion chart"""
        if total is None:
            total = [100] * len(labels)
        
        colors = self._get_colors(palette, len(labels))
        self._apply_style()
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        y_pos = np.arange(len(labels))
        
        # Background bars (total)
        ax.barh(y_pos, total, color='#E0E0E0', height=0.6)
        
        # Progress bars
        bars = ax.barh(y_pos, completed, color=colors, height=0.6)
        
        ax.set_yticks(y_pos)
        ax.set_yticklabels(labels)
        ax.set_xlabel('Progress')
        
        # Add percentage labels
        for i, (comp, tot) in enumerate(zip(completed, total)):
            pct = (comp / tot) * 100 if tot > 0 else 0
            ax.text(comp + 1, i, f'{pct:.0f}%', va='center', fontsize=10)
        
        if title:
            ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        ax.set_xlim(0, max(total) * 1.15)
        plt.tight_layout()
        
        return self._save_chart(fig, output_path, 'progress_chart')
    
    def create_stat_card(
        self,
        value: str,
        label: str,
        subtitle: str = '',
        color: str = '#003366',
        output_path: str = None
    ) -> str:
        """Create a statistic highlight card"""
        fig, ax = plt.subplots(figsize=(4, 3))
        
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')
        
        # Background
        rect = mpatches.FancyBboxPatch((0.05, 0.05), 0.9, 0.9,
                                        boxstyle="round,pad=0.02",
                                        facecolor=color, edgecolor='none')
        ax.add_patch(rect)
        
        # Value
        ax.text(0.5, 0.55, value, ha='center', va='center',
               fontsize=36, fontweight='bold', color='white')
        
        # Label
        ax.text(0.5, 0.25, label, ha='center', va='center',
               fontsize=14, color='white', alpha=0.9)
        
        if subtitle:
            ax.text(0.5, 0.12, subtitle, ha='center', va='center',
                   fontsize=10, color='white', alpha=0.7)
        
        plt.tight_layout()
        
        return self._save_chart(fig, output_path, 'stat_card')
    
    def _save_chart(self, fig, output_path: str, prefix: str) -> str:
        """Save chart to file and return path"""
        if output_path is None:
            import uuid
            output_path = str(self._temp_dir / f"{prefix}_{uuid.uuid4().hex[:8]}.png")
        
        fig.savefig(output_path, dpi=150, bbox_inches='tight',
                   facecolor='white', edgecolor='none')
        plt.close(fig)
        
        return output_path
    
    def get_chart_as_bytes(self, fig) -> bytes:
        """Get chart as bytes for embedding"""
        buffer = io.BytesIO()
        fig.savefig(buffer, format='png', dpi=150, bbox_inches='tight',
                   facecolor='white', edgecolor='none')
        buffer.seek(0)
        plt.close(fig)
        return buffer.read()
    
    def suggest_chart_type(self, data_description: str) -> str:
        """Suggest appropriate chart type based on data description"""
        desc_lower = data_description.lower()
        
        if any(word in desc_lower for word in ['compare', 'versus', 'vs', 'comparison']):
            return 'comparison'
        elif any(word in desc_lower for word in ['percentage', 'proportion', 'share', 'distribution']):
            return 'pie'
        elif any(word in desc_lower for word in ['trend', 'over time', 'growth', 'change']):
            return 'line'
        elif any(word in desc_lower for word in ['progress', 'completion', 'status']):
            return 'progress'
        elif any(word in desc_lower for word in ['timeline', 'milestone', 'event', 'history']):
            return 'timeline'
        else:
            return 'bar'
    
    def cleanup_temp_files(self):
        """Clean up temporary chart files"""
        import shutil
        if self._temp_dir.exists():
            shutil.rmtree(self._temp_dir)
            self._temp_dir.mkdir(exist_ok=True)


# Convenience functions
def create_chart(
    chart_type: str,
    data: Dict[str, Any],
    title: str = '',
    palette: str = 'corporate',
    output_path: str = None
) -> str:
    """Quick chart creation function"""
    engine = InfographicEngine(palette)
    
    if chart_type == 'bar':
        return engine.create_bar_chart(
            data['labels'], data['values'], title,
            output_path=output_path
        )
    elif chart_type == 'pie':
        return engine.create_pie_chart(
            data['labels'], data['values'], title,
            output_path=output_path
        )
    elif chart_type == 'line':
        return engine.create_line_chart(
            data['x'], data['y_series'], title,
            output_path=output_path
        )
    else:
        return engine.create_bar_chart(
            data['labels'], data['values'], title,
            output_path=output_path
        )
