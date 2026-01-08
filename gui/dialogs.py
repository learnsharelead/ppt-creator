"""
Dialog windows for the PowerPoint Generator
"""
import customtkinter as ctk
from typing import Callable, Optional, Dict, Any


class BaseDialog(ctk.CTkToplevel):
    """Base dialog class"""
    
    def __init__(self, parent, title: str, size: tuple = (500, 400)):
        super().__init__(parent)
        self.title(title)
        self.geometry(f"{size[0]}x{size[1]}")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        
        # Center on parent
        self.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() - size[0]) // 2
        y = parent.winfo_y() + (parent.winfo_height() - size[1]) // 2
        self.geometry(f"+{x}+{y}")
        
        self.result = None
    
    def get_result(self):
        return self.result


class APIKeyDialog(BaseDialog):
    """Dialog for entering API key"""
    
    def __init__(self, parent, current_key: str = ''):
        super().__init__(parent, "API Key Settings", (450, 250))
        
        # Header
        header = ctk.CTkLabel(
            self, text="🔑 Google Gemini API Key",
            font=("Segoe UI", 18, "bold")
        )
        header.pack(pady=(20, 10))
        
        # Instructions
        instructions = ctk.CTkLabel(
            self,
            text="Enter your Google Gemini API key to enable AI features.\n"
                 "Get your key from: https://makersuite.google.com/app/apikey",
            font=("Segoe UI", 11),
            text_color="gray"
        )
        instructions.pack(pady=(0, 20))
        
        # API Key entry
        self.key_entry = ctk.CTkEntry(
            self,
            width=380,
            height=40,
            placeholder_text="Enter your API key...",
            show="•"
        )
        self.key_entry.pack(pady=10)
        if current_key:
            self.key_entry.insert(0, current_key)
        
        # Show/Hide button
        self.show_var = ctk.BooleanVar(value=False)
        show_btn = ctk.CTkCheckBox(
            self, text="Show key",
            variable=self.show_var,
            command=self._toggle_show
        )
        show_btn.pack(pady=5)
        
        # Buttons
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=20)
        
        cancel_btn = ctk.CTkButton(
            btn_frame, text="Cancel", width=100,
            fg_color="gray", command=self.destroy
        )
        cancel_btn.pack(side="left", padx=10)
        
        save_btn = ctk.CTkButton(
            btn_frame, text="Save", width=100,
            command=self._save
        )
        save_btn.pack(side="left", padx=10)
    
    def _toggle_show(self):
        self.key_entry.configure(show="" if self.show_var.get() else "•")
    
    def _save(self):
        self.result = self.key_entry.get().strip()
        self.destroy()


class SettingsDialog(BaseDialog):
    """Application settings dialog"""
    
    def __init__(self, parent, current_settings: Dict = None):
        super().__init__(parent, "Settings", (550, 500))
        self.settings = current_settings or {}
        
        # Create tabview
        tabview = ctk.CTkTabview(self, width=500, height=400)
        tabview.pack(pady=10, padx=20, fill="both", expand=True)
        
        # General tab
        general_tab = tabview.add("General")
        self._create_general_settings(general_tab)
        
        # Appearance tab
        appearance_tab = tabview.add("Appearance")
        self._create_appearance_settings(appearance_tab)
        
        # AI tab
        ai_tab = tabview.add("AI Settings")
        self._create_ai_settings(ai_tab)
        
        # Buttons
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=10)
        
        cancel_btn = ctk.CTkButton(
            btn_frame, text="Cancel", width=100,
            fg_color="gray", command=self.destroy
        )
        cancel_btn.pack(side="left", padx=10)
        
        save_btn = ctk.CTkButton(
            btn_frame, text="Save Settings", width=120,
            command=self._save
        )
        save_btn.pack(side="left", padx=10)
    
    def _create_general_settings(self, parent):
        # Default style
        style_label = ctk.CTkLabel(parent, text="Default Presentation Style:")
        style_label.pack(anchor="w", pady=(10, 5))
        
        self.style_var = ctk.StringVar(value=self.settings.get('style', 'professional'))
        style_menu = ctk.CTkOptionMenu(
            parent,
            values=['professional', 'creative', 'academic', 'business', 'minimalist', 'tech', 'vibrant', 'dark'],
            variable=self.style_var
        )
        style_menu.pack(anchor="w")
        
        # Default slides
        slides_label = ctk.CTkLabel(parent, text="Default Number of Slides:")
        slides_label.pack(anchor="w", pady=(15, 5))
        
        self.slides_var = ctk.IntVar(value=self.settings.get('num_slides', 10))
        slides_slider = ctk.CTkSlider(
            parent, from_=5, to=25,
            variable=self.slides_var,
            number_of_steps=20
        )
        slides_slider.pack(anchor="w", fill="x", padx=(0, 20))
        
        # Auto-save
        self.autosave_var = ctk.BooleanVar(value=self.settings.get('auto_save', True))
        autosave_check = ctk.CTkCheckBox(
            parent, text="Auto-save presentations",
            variable=self.autosave_var
        )
        autosave_check.pack(anchor="w", pady=15)
    
    def _create_appearance_settings(self, parent):
        # Theme
        theme_label = ctk.CTkLabel(parent, text="Application Theme:")
        theme_label.pack(anchor="w", pady=(10, 5))
        
        self.theme_var = ctk.StringVar(value=self.settings.get('theme', 'dark'))
        theme_menu = ctk.CTkOptionMenu(
            parent,
            values=['dark', 'light', 'system'],
            variable=self.theme_var
        )
        theme_menu.pack(anchor="w")
        
        # Color scheme
        scheme_label = ctk.CTkLabel(parent, text="Default Color Scheme:")
        scheme_label.pack(anchor="w", pady=(15, 5))
        
        self.scheme_var = ctk.StringVar(value=self.settings.get('color_scheme', 'corporate_blue'))
        scheme_menu = ctk.CTkOptionMenu(
            parent,
            values=['corporate_blue', 'executive_gray', 'success_green', 'innovation_purple', 'energy_orange', 'tech_dark'],
            variable=self.scheme_var
        )
        scheme_menu.pack(anchor="w")
    
    def _create_ai_settings(self, parent):
        # Research toggle
        self.research_var = ctk.BooleanVar(value=self.settings.get('include_research', True))
        research_check = ctk.CTkCheckBox(
            parent, text="Enable AI Research for presentations",
            variable=self.research_var
        )
        research_check.pack(anchor="w", pady=(10, 5))
        
        # Speaker notes
        self.notes_var = ctk.BooleanVar(value=self.settings.get('speaker_notes', True))
        notes_check = ctk.CTkCheckBox(
            parent, text="Generate speaker notes",
            variable=self.notes_var
        )
        notes_check.pack(anchor="w", pady=5)
        
        # Emoji intensity
        emoji_label = ctk.CTkLabel(parent, text="Default Emoji Intensity:")
        emoji_label.pack(anchor="w", pady=(15, 5))
        
        self.emoji_var = ctk.StringVar(value=self.settings.get('emoji_intensity', 'moderate'))
        emoji_menu = ctk.CTkOptionMenu(
            parent,
            values=['none', 'minimal', 'moderate', 'abundant'],
            variable=self.emoji_var
        )
        emoji_menu.pack(anchor="w")
    
    def _save(self):
        emoji_map = {'none': 0, 'minimal': 1, 'moderate': 2, 'abundant': 3}
        self.result = {
            'style': self.style_var.get(),
            'num_slides': int(self.slides_var.get()),
            'auto_save': self.autosave_var.get(),
            'theme': self.theme_var.get(),
            'color_scheme': self.scheme_var.get(),
            'include_research': self.research_var.get(),
            'speaker_notes': self.notes_var.get(),
            'emoji_intensity': emoji_map.get(self.emoji_var.get(), 2)
        }
        self.destroy()


class PromptPreviewDialog(BaseDialog):
    """Dialog to preview enhanced prompt"""
    
    def __init__(self, parent, original: str, enhanced: str):
        super().__init__(parent, "Enhanced Prompt Preview", (700, 500))
        
        # Header
        header = ctk.CTkLabel(
            self, text="✨ Prompt Enhancement Preview",
            font=("Segoe UI", 18, "bold")
        )
        header.pack(pady=(15, 10))
        
        # Original prompt
        orig_label = ctk.CTkLabel(self, text="Original Prompt:", anchor="w")
        orig_label.pack(anchor="w", padx=20, pady=(10, 5))
        
        orig_text = ctk.CTkTextbox(self, height=80, width=640)
        orig_text.pack(padx=20)
        orig_text.insert("1.0", original)
        orig_text.configure(state="disabled")
        
        # Arrow
        arrow = ctk.CTkLabel(self, text="⬇️ Enhanced", font=("Segoe UI", 14))
        arrow.pack(pady=10)
        
        # Enhanced prompt
        enh_label = ctk.CTkLabel(self, text="Enhanced Prompt:", anchor="w")
        enh_label.pack(anchor="w", padx=20, pady=(0, 5))
        
        enh_text = ctk.CTkTextbox(self, height=200, width=640)
        enh_text.pack(padx=20)
        enh_text.insert("1.0", enhanced)
        enh_text.configure(state="disabled")
        
        # Buttons
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=15)
        
        use_orig_btn = ctk.CTkButton(
            btn_frame, text="Use Original", width=120,
            fg_color="gray", command=lambda: self._select('original')
        )
        use_orig_btn.pack(side="left", padx=10)
        
        use_enh_btn = ctk.CTkButton(
            btn_frame, text="Use Enhanced", width=120,
            command=lambda: self._select('enhanced')
        )
        use_enh_btn.pack(side="left", padx=10)
    
    def _select(self, choice):
        self.result = choice
        self.destroy()


class ResearchDialog(BaseDialog):
    """Research results dialog"""
    
    def __init__(self, parent, research_data: Dict):
        super().__init__(parent, "Research Results", (750, 600))
        
        # Header
        header = ctk.CTkLabel(
            self, text=f"🔍 Research: {research_data.get('topic', 'Topic')}",
            font=("Segoe UI", 18, "bold")
        )
        header.pack(pady=(15, 10))
        
        # Scrollable content
        scroll_frame = ctk.CTkScrollableFrame(self, width=700, height=450)
        scroll_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        # Executive Summary
        self._add_section(scroll_frame, "📋 Executive Summary",
                         research_data.get('executive_summary', ''))
        
        # Key Facts
        facts = research_data.get('key_facts', [])
        if facts:
            facts_text = '\n'.join([f"• {fact}" for fact in facts])
            self._add_section(scroll_frame, "💡 Key Facts", facts_text)
        
        # Trends
        trends = research_data.get('trends', [])
        if trends:
            trends_text = '\n'.join([f"• {trend}" for trend in trends])
            self._add_section(scroll_frame, "📈 Current Trends", trends_text)
        
        # Statistics
        stats = research_data.get('statistics', [])
        if stats:
            stats_text = '\n'.join([
                f"• {s.get('stat', '')} ({s.get('source', 'N/A')}, {s.get('year', '')})"
                for s in stats
            ])
            self._add_section(scroll_frame, "📊 Statistics", stats_text)
        
        # Buttons
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=10)
        
        close_btn = ctk.CTkButton(
            btn_frame, text="Close", width=100,
            fg_color="gray", command=self.destroy
        )
        close_btn.pack(side="left", padx=10)
        
        export_btn = ctk.CTkButton(
            btn_frame, text="Export", width=100,
            command=lambda: self._export(research_data)
        )
        export_btn.pack(side="left", padx=10)
    
    def _add_section(self, parent, title: str, content: str):
        label = ctk.CTkLabel(parent, text=title, font=("Segoe UI", 14, "bold"))
        label.pack(anchor="w", pady=(10, 5))
        
        text = ctk.CTkTextbox(parent, height=100, width=680)
        text.pack(fill="x", pady=(0, 10))
        text.insert("1.0", content)
        text.configure(state="disabled")
    
    def _export(self, data):
        self.result = 'export'
        self.destroy()


class AboutDialog(BaseDialog):
    """About dialog"""
    
    def __init__(self, parent):
        super().__init__(parent, "About", (400, 350))
        
        # Logo/Title
        title = ctk.CTkLabel(
            self, text="🎨 AI PowerPoint Generator",
            font=("Segoe UI", 22, "bold")
        )
        title.pack(pady=(30, 5))
        
        version = ctk.CTkLabel(
            self, text="Version 1.0.0",
            font=("Segoe UI", 12),
            text_color="gray"
        )
        version.pack()
        
        # Description
        desc = ctk.CTkLabel(
            self,
            text="Create stunning presentations with\n"
                 "AI-powered content generation, smart emojis,\n"
                 "and professional infographics.",
            font=("Segoe UI", 12),
            justify="center"
        )
        desc.pack(pady=20)
        
        # Features
        features = ctk.CTkLabel(
            self,
            text="✨ AI Content Generation\n"
                 "🎯 Smart Prompt Enhancement\n"
                 "😊 1000+ Emojis\n"
                 "📊 Dynamic Infographics\n"
                 "🔍 Research Assistant",
            font=("Segoe UI", 11),
            justify="left"
        )
        features.pack(pady=10)
        
        # Close button
        close_btn = ctk.CTkButton(
            self, text="Close", width=100,
            command=self.destroy
        )
        close_btn.pack(pady=20)
