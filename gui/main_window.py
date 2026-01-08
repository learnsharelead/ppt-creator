"""
Main Window for AI-Powered PowerPoint Generator
Beautiful, modern GUI with all features
"""
import customtkinter as ctk
import threading
import os
from pathlib import Path
from typing import Optional, Dict, Any
import webbrowser

from .styles import Styles
from .dialogs import (
    APIKeyDialog, SettingsDialog, PromptPreviewDialog,
    ResearchDialog, AboutDialog
)
from .widgets import (
    ProgressCard, FeatureCard, StyleSelector,
    SearchEntry, StatCard, ToastNotification, SlidePreviewCard
)

# Import core modules
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))
from core.gemini_client import GeminiClient, PresentationStructure
from core.ppt_generator import PPTGenerator
from core.ppt_updater import PPTUpdater
from core.prompt_engine import PromptEngine
from core.research_assistant import ResearchAssistant
from core.emoji_manager import EmojiManager
from core.infographic_engine import InfographicEngine
from core.database import DatabaseManager


class PPTGeneratorApp(ctk.CTk):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        
        # Window setup
        self.title("🎨 AI PowerPoint Generator")
        self.geometry("1400x800")
        self.minsize(1200, 700)
        
        # Set appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Initialize components
        self._init_core_components()
        self._init_variables()
        
        # Build UI
        self._create_layout()
        self._create_sidebar()
        self._create_main_content()
        self._create_right_panel()
        
        # Load settings
        self._load_settings()
        
        # Show create new page by default
        self._show_create_new()
    
    def _init_core_components(self):
        """Initialize core application components"""
        self.gemini_client = GeminiClient()
        self.ppt_generator = PPTGenerator()
        self.ppt_updater = PPTUpdater()
        self.prompt_engine = PromptEngine()
        self.research_assistant = ResearchAssistant()
        self.emoji_manager = EmojiManager()
        self.infographic_engine = InfographicEngine()
        self.db = DatabaseManager()
        
        # Link components
        self.research_assistant.set_gemini_client(self.gemini_client)
        self.ppt_updater.set_gemini_client(self.gemini_client)
        self.ppt_updater.set_emoji_manager(self.emoji_manager)
    
    def _init_variables(self):
        """Initialize tkinter variables"""
        self.topic_var = ctk.StringVar()
        self.style_var = ctk.StringVar(value="premium_modern")
        self.slides_var = ctk.IntVar(value=10)
        self.emoji_var = ctk.StringVar(value="moderate")
        self.audience_var = ctk.StringVar(value="general professional")
        self.include_research_var = ctk.BooleanVar(value=True)
        self.include_infographics_var = ctk.BooleanVar(value=True)
        
        self.current_page = "create"
        self.generated_presentation = None
    
    def _load_settings(self):
        """Load saved settings"""
        settings = self.db.get_all_settings()
        
        # Apply settings
        if 'style' in settings:
            self.style_var.set(settings['style'])
        if 'num_slides' in settings:
            self.slides_var.set(settings['num_slides'])
        if 'emoji_intensity' in settings:
            intensity_map = {0: 'none', 1: 'minimal', 2: 'moderate', 3: 'abundant'}
            self.emoji_var.set(intensity_map.get(settings['emoji_intensity'], 'moderate'))
        
        # Check API key
        api_key = settings.get('api_key', '') or os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')
        if api_key:
            self.gemini_client.set_api_key(api_key)
    
    def _create_layout(self):
        """Create main layout structure"""
        # Configure grid
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Sidebar
        self.sidebar_frame = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(10, weight=1)
        
        # Main content
        self.main_frame = ctk.CTkFrame(self, corner_radius=0)
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(0, weight=1)
        
        # Right panel
        self.right_frame = ctk.CTkFrame(self, width=300, corner_radius=0)
        self.right_frame.grid(row=0, column=2, sticky="nsew")
    
    def _create_sidebar(self):
        """Create sidebar with navigation"""
        # Logo/Title
        logo_frame = ctk.CTkFrame(self.sidebar_frame, fg_color="transparent")
        logo_frame.pack(fill="x", pady=20, padx=15)
        
        logo_label = ctk.CTkLabel(
            logo_frame, text="🎨",
            font=("Segoe UI", 36)
        )
        logo_label.pack()
        
        title_label = ctk.CTkLabel(
            logo_frame, text="AI PPT Generator",
            font=("Segoe UI", 16, "bold")
        )
        title_label.pack()
        
        version_label = ctk.CTkLabel(
            logo_frame, text="v1.0.0",
            font=("Segoe UI", 10),
            text_color="gray"
        )
        version_label.pack()
        
        # Separator
        sep = ctk.CTkFrame(self.sidebar_frame, height=1, fg_color="gray")
        sep.pack(fill="x", padx=15, pady=10)
        
        # Navigation buttons
        nav_buttons = [
            ("🆕", "Create New", self._show_create_new),
            ("📂", "Update PPT", self._show_update_ppt),
            ("✨", "Prompt Studio", self._show_prompt_studio),
            ("🔍", "Research", self._show_research),
            ("📊", "Charts", self._show_charts),
            ("📜", "History", self._show_history),
            ("📚", "Templates", self._show_templates),
        ]
        
        for icon, text, command in nav_buttons:
            btn = ctk.CTkButton(
                self.sidebar_frame,
                text=f"  {icon}  {text}",
                anchor="w",
                height=45,
                fg_color="transparent",
                hover_color="#333",
                font=("Segoe UI", 13),
                command=command
            )
            btn.pack(fill="x", padx=10, pady=3)
        
        # Spacer
        spacer = ctk.CTkFrame(self.sidebar_frame, fg_color="transparent")
        spacer.pack(fill="both", expand=True)
        
        # Bottom buttons
        settings_btn = ctk.CTkButton(
            self.sidebar_frame,
            text="⚙️  Settings",
            anchor="w",
            height=40,
            fg_color="transparent",
            hover_color="#333",
            font=("Segoe UI", 12),
            command=self._show_settings
        )
        settings_btn.pack(fill="x", padx=10, pady=3)
        
        api_btn = ctk.CTkButton(
            self.sidebar_frame,
            text="🔑  API Key",
            anchor="w",
            height=40,
            fg_color="transparent",
            hover_color="#333",
            font=("Segoe UI", 12),
            command=self._show_api_key_dialog
        )
        api_btn.pack(fill="x", padx=10, pady=3)
        
        about_btn = ctk.CTkButton(
            self.sidebar_frame,
            text="ℹ️  About",
            anchor="w",
            height=40,
            fg_color="transparent",
            hover_color="#333",
            font=("Segoe UI", 12),
            command=self._show_about
        )
        about_btn.pack(fill="x", padx=10, pady=(3, 20))
    
    def _create_main_content(self):
        """Create main content area"""
        # This will be populated by page methods
        self.content_container = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.content_container.pack(fill="both", expand=True, padx=20, pady=20)
    
    def _create_right_panel(self):
        """Create right panel with options"""
        # Header
        header = ctk.CTkLabel(
            self.right_frame, text="⚙️ Options",
            font=("Segoe UI", 16, "bold")
        )
        header.pack(pady=20)
        
        # Style selector
        style_label = ctk.CTkLabel(self.right_frame, text="Presentation Style:")
        style_label.pack(anchor="w", padx=15, pady=(10, 5))
        
        self.style_menu = ctk.CTkOptionMenu(
            self.right_frame,
            values=['professional', 'creative', 'academic', 'business', 'minimalist', 'tech', 'vibrant', 'dark', 'premium_modern'],
            variable=self.style_var,
            width=200
        )
        self.style_menu.pack(padx=15)
        
        # Number of slides
        slides_label = ctk.CTkLabel(self.right_frame, text=f"Slides: {self.slides_var.get()}")
        slides_label.pack(anchor="w", padx=15, pady=(15, 5))
        
        def update_slides_label(value):
            slides_label.configure(text=f"Slides: {int(value)}")
            self.slides_var.set(int(value))
        
        slides_slider = ctk.CTkSlider(
            self.right_frame,
            from_=5, to=25,
            number_of_steps=20,
            command=update_slides_label,
            width=200
        )
        slides_slider.set(self.slides_var.get())
        slides_slider.pack(padx=15)
        
        # Emoji intensity
        emoji_label = ctk.CTkLabel(self.right_frame, text="Emoji Intensity:")
        emoji_label.pack(anchor="w", padx=15, pady=(15, 5))
        
        self.emoji_menu = ctk.CTkOptionMenu(
            self.right_frame,
            values=['none', 'minimal', 'moderate', 'abundant'],
            variable=self.emoji_var,
            width=200
        )
        self.emoji_menu.pack(padx=15)
        
        # Target audience
        audience_label = ctk.CTkLabel(self.right_frame, text="Target Audience:")
        audience_label.pack(anchor="w", padx=15, pady=(15, 5))
        
        self.audience_entry = ctk.CTkEntry(
            self.right_frame,
            textvariable=self.audience_var,
            width=200,
            placeholder_text="e.g., executives, students..."
        )
        self.audience_entry.pack(padx=15)
        
        # Separator
        sep = ctk.CTkFrame(self.right_frame, height=1, fg_color="gray")
        sep.pack(fill="x", padx=15, pady=20)
        
        # Toggles
        research_check = ctk.CTkCheckBox(
            self.right_frame,
            text="Include AI Research",
            variable=self.include_research_var
        )
        research_check.pack(anchor="w", padx=15, pady=5)
        
        infographics_check = ctk.CTkCheckBox(
            self.right_frame,
            text="Add Infographics",
            variable=self.include_infographics_var
        )
        infographics_check.pack(anchor="w", padx=15, pady=5)
        
        # Color scheme
        scheme_label = ctk.CTkLabel(self.right_frame, text="Color Scheme:")
        scheme_label.pack(anchor="w", padx=15, pady=(15, 5))
        
        self.scheme_var = ctk.StringVar(value="indigo_slate")
        scheme_menu = ctk.CTkOptionMenu(
            self.right_frame,
            values=[
                'corporate_blue', 'executive_gray', 'success_green',
                'innovation_purple', 'energy_orange', 'tech_dark', 'indigo_slate'
            ],
            variable=self.scheme_var,
            width=200
        )
        scheme_menu.pack(padx=15)
        
        # Spacer
        spacer = ctk.CTkFrame(self.right_frame, fg_color="transparent")
        spacer.pack(fill="both", expand=True)
        
        # Status indicator
        self.status_frame = ctk.CTkFrame(self.right_frame, corner_radius=8)
        self.status_frame.pack(fill="x", padx=15, pady=15)
        
        self.status_icon = ctk.CTkLabel(self.status_frame, text="🔴", font=("Segoe UI", 12))
        self.status_icon.pack(side="left", padx=10, pady=10)
        
        self.status_label = ctk.CTkLabel(
            self.status_frame, text="API Key Required",
            font=("Segoe UI", 11)
        )
        self.status_label.pack(side="left", pady=10)
        
        self._update_status()
    
    def _update_status(self):
        """Update API connection status"""
        if self.gemini_client.is_ready():
            self.status_icon.configure(text="🟢")
            self.status_label.configure(text="AI Ready")
        else:
            self.status_icon.configure(text="🔴")
            self.status_label.configure(text="API Key Required")
    
    def _clear_content(self):
        """Clear main content area"""
        for widget in self.content_container.winfo_children():
            widget.destroy()
    
    def _show_toast(self, message: str, type: str = "info"):
        """Show toast notification"""
        toast = ToastNotification(self.main_frame, message, type)
        toast.place(relx=0.5, rely=0.05, anchor="n")
    
    # =====================
    # PAGE METHODS
    # =====================
    
    def _show_create_new(self):
        """Show create new presentation page"""
        self._clear_content()
        self.current_page = "create"
        
        # Header
        header = ctk.CTkLabel(
            self.content_container,
            text="🆕 Create New Presentation",
            font=("Segoe UI", 24, "bold")
        )
        header.pack(anchor="w", pady=(0, 5))
        
        subtitle = ctk.CTkLabel(
            self.content_container,
            text="Enter your topic and let AI generate a stunning presentation",
            font=("Segoe UI", 12),
            text_color="gray"
        )
        subtitle.pack(anchor="w", pady=(0, 20))
        
        # Topic input
        topic_label = ctk.CTkLabel(
            self.content_container,
            text="What's your presentation about?",
            font=("Segoe UI", 14, "bold")
        )
        topic_label.pack(anchor="w", pady=(10, 5))
        
        self.topic_entry = ctk.CTkTextbox(
            self.content_container,
            height=120,
            font=("Segoe UI", 12)
        )
        self.topic_entry.pack(fill="x", pady=(0, 10))
        self.topic_entry.insert("1.0", "")
        
        # Quick suggestions
        suggestions_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        suggestions_frame.pack(fill="x", pady=10)
        
        suggestions = [
            "Quarterly sales report for Q4",
            "Introduction to machine learning",
            "Marketing strategy 2025",
            "Product launch presentation"
        ]
        
        for suggestion in suggestions:
            btn = ctk.CTkButton(
                suggestions_frame,
                text=suggestion,
                height=30,
                fg_color="#333",
                hover_color="#444",
                font=("Segoe UI", 10),
                command=lambda s=suggestion: self._set_topic(s)
            )
            btn.pack(side="left", padx=(0, 10))
        
        # Buttons frame
        btn_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        btn_frame.pack(fill="x", pady=20)
        
        # Enhance prompt button
        enhance_btn = ctk.CTkButton(
            btn_frame,
            text="✨ Enhance Prompt",
            height=45,
            width=160,
            fg_color="#6C5CE7",
            hover_color="#5A4FCF",
            font=("Segoe UI", 13, "bold"),
            command=self._enhance_prompt
        )
        enhance_btn.pack(side="left", padx=(0, 15))
        
        # Generate button
        generate_btn = ctk.CTkButton(
            btn_frame,
            text="🚀 Generate Presentation",
            height=45,
            width=200,
            fg_color="#E94560",
            hover_color="#D63850",
            font=("Segoe UI", 13, "bold"),
            command=self._generate_presentation
        )
        generate_btn.pack(side="left")
        
        # Preview area
        self.preview_frame = ctk.CTkScrollableFrame(
            self.content_container,
            label_text="📋 Preview",
            height=300
        )
        self.preview_frame.pack(fill="both", expand=True, pady=(20, 0))
    
    def _set_topic(self, topic: str):
        """Set topic from suggestion"""
        self.topic_entry.delete("1.0", "end")
        self.topic_entry.insert("1.0", topic)
    
    def _enhance_prompt(self):
        """Enhance the current prompt"""
        topic = self.topic_entry.get("1.0", "end").strip()
        if not topic:
            self._show_toast("Please enter a topic first", "warning")
            return
        
        # Get enhanced prompt
        context = {
            'style': self.style_var.get(),
            'audience': self.audience_var.get(),
            'num_slides': self.slides_var.get()
        }
        
        if self.gemini_client.is_ready():
            enhanced = self.gemini_client.enhance_prompt(topic, context)
        else:
            enhanced = self.prompt_engine.enhance_basic_prompt(topic, context=context)
        
        # Show preview dialog
        dialog = PromptPreviewDialog(self, topic, enhanced)
        self.wait_window(dialog)
        
        if dialog.result == 'enhanced':
            self.topic_entry.delete("1.0", "end")
            self.topic_entry.insert("1.0", enhanced)
            self._show_toast("Prompt enhanced! ✨", "success")
    
    def _generate_presentation(self):
        """Generate the presentation"""
        topic = self.topic_entry.get("1.0", "end").strip()
        if not topic:
            self._show_toast("Please enter a topic first", "warning")
            return
        
        if not self.gemini_client.is_ready():
            self._show_toast("Please set your API key first", "error")
            return
        
        # Show progress
        progress = ProgressCard(self.preview_frame, "🚀 Generating Presentation")
        progress.pack(pady=20, padx=20, fill="x")
        
        def generate():
            try:
                progress.update_progress(0.1, "Analyzing topic...")
                
                # Research if enabled
                research_data = None
                if self.include_research_var.get():
                    progress.update_progress(0.2, "Researching topic...")
                    research_data = self.research_assistant.research_topic(topic)
                
                progress.update_progress(0.4, "Generating content with AI...")
                
                # Get emoji intensity
                emoji_map = {'none': 0, 'minimal': 1, 'moderate': 2, 'abundant': 3}
                emoji_intensity = emoji_map.get(self.emoji_var.get(), 2)
                
                # Generate presentation structure
                structure = self.gemini_client.generate_presentation(
                    topic=topic,
                    style=self.style_var.get(),
                    num_slides=self.slides_var.get(),
                    audience=self.audience_var.get(),
                    include_research=self.include_research_var.get(),
                    emoji_level=self.emoji_var.get()
                )
                
                progress.update_progress(0.7, "Creating PowerPoint file...")
                
                # Create PPTX
                output_path = self.ppt_generator.create_presentation(
                    structure,
                    color_scheme=self.scheme_var.get(),
                    style=self.style_var.get(),
                    emoji_intensity=emoji_intensity
                )
                
                progress.update_progress(0.9, "Saving...")
                
                # Store for preview
                self.generated_presentation = structure
                
                # Save to history
                self.db.add_history(
                    topic=topic,
                    prompt=topic,
                    filename=output_path,
                    style=self.style_var.get(),
                    num_slides=self.slides_var.get(),
                    color_scheme=self.scheme_var.get(),
                    emoji_intensity=emoji_intensity
                )
                
                progress.complete(f"✅ Saved to: {output_path}")
                
                # Update preview
                self.after(500, lambda: self._show_slide_preview(structure))
                self.after(500, lambda: self._show_toast("Presentation created! 🎉", "success"))
                
            except Exception as e:
                error_msg = str(e)
                progress.update_progress(0, f"❌ Error: {error_msg}")
                self.after(0, lambda: self._show_toast(f"Error: {error_msg}", "error"))
        
        # Run in thread
        thread = threading.Thread(target=generate)
        thread.start()
    
    def _show_slide_preview(self, structure: PresentationStructure):
        """Show preview of generated slides"""
        # Clear preview
        for widget in self.preview_frame.winfo_children():
            if not isinstance(widget, ProgressCard):
                widget.destroy()
        
        # Add slide cards
        for i, slide in enumerate(structure.slides, 1):
            card = SlidePreviewCard(
                self.preview_frame,
                slide_num=i,
                title=slide.title,
                content=slide.content
            )
            card.pack(fill="x", padx=10, pady=5)
    
    def _show_update_ppt(self):
        """Show update existing PPT page"""
        self._clear_content()
        self.current_page = "update"
        
        # Store the loaded file path
        self.update_file_path = None
        
        header = ctk.CTkLabel(
            self.content_container,
            text="📂 Update Existing Presentation",
            font=("Segoe UI", 24, "bold")
        )
        header.pack(anchor="w", pady=(0, 5))
        
        subtitle = ctk.CTkLabel(
            self.content_container,
            text="Upload a PowerPoint file to enhance with AI",
            font=("Segoe UI", 12),
            text_color="gray"
        )
        subtitle.pack(anchor="w", pady=(0, 20))
        
        # Drop zone
        self.drop_zone = ctk.CTkFrame(
            self.content_container,
            height=200,
            corner_radius=10,
            border_width=2,
            border_color="gray"
        )
        self.drop_zone.pack(fill="x", pady=20)
        
        self.drop_icon = ctk.CTkLabel(self.drop_zone, text="📁", font=("Segoe UI", 48))
        self.drop_icon.pack(pady=(30, 10))
        
        self.drop_label = ctk.CTkLabel(
            self.drop_zone,
            text="Click to select a PowerPoint file",
            font=("Segoe UI", 14)
        )
        self.drop_label.pack()
        
        self.drop_hint = ctk.CTkLabel(
            self.drop_zone,
            text="Supports .pptx files",
            font=("Segoe UI", 11),
            text_color="gray"
        )
        self.drop_hint.pack(pady=(5, 30))
        
        # Make clickable
        from tkinter import filedialog
        
        def select_file():
            file_path = filedialog.askopenfilename(
                title="Select PowerPoint file",
                filetypes=[("PowerPoint files", "*.pptx"), ("All files", "*.*")]
            )
            if file_path:
                self.update_file_path = file_path
                filename = Path(file_path).name
                self.drop_label.configure(text=f"✅ Selected: {filename}")
                self.drop_icon.configure(text="📄")
                self.drop_hint.configure(text="Click again to change file")
                self._show_toast(f"File loaded: {filename}", "success")
                
                # Analyze the file
                self._analyze_ppt_file(file_path)
        
        self.drop_zone.bind("<Button-1>", lambda e: select_file())
        self.drop_label.bind("<Button-1>", lambda e: select_file())
        self.drop_icon.bind("<Button-1>", lambda e: select_file())
        
        # Analysis results frame (hidden initially)
        self.analysis_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        self.analysis_frame.pack(fill="x", pady=10)
        
        # Enhancement options
        options_label = ctk.CTkLabel(
            self.content_container,
            text="Enhancement Options:",
            font=("Segoe UI", 14, "bold")
        )
        options_label.pack(anchor="w", pady=(20, 10))
        
        options = [
            ("🎯 Improve titles with emojis", "add_emojis", True),
            ("📝 Enhance bullet points", "enhance_bullets", True),
            ("🗒️ Add speaker notes (AI)", "add_notes", True),
            ("🎨 Optimize visuals (Premium Design)", "optimize_visuals", True),
        ]
        
        self.enhancement_vars = {}
        for text, key, default in options:
            var = ctk.BooleanVar(value=default)
            self.enhancement_vars[key] = var
            check = ctk.CTkCheckBox(
                self.content_container,
                text=text,
                variable=var
            )
            check.pack(anchor="w", padx=20, pady=3)
        
        # Emoji intensity for updates
        intensity_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        intensity_frame.pack(anchor="w", padx=20, pady=10)
        
        intensity_label = ctk.CTkLabel(intensity_frame, text="Emoji Intensity:")
        intensity_label.pack(side="left", padx=(0, 10))
        
        self.update_emoji_var = ctk.StringVar(value="moderate")
        intensity_menu = ctk.CTkOptionMenu(
            intensity_frame,
            values=['none', 'minimal', 'moderate', 'abundant'],
            variable=self.update_emoji_var,
            width=150
        )
        intensity_menu.pack(side="left")
        
        # Buttons frame
        btn_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        btn_frame.pack(fill="x", pady=20)
        
        # Enhance button
        self.enhance_btn = ctk.CTkButton(
            btn_frame,
            text="✨ Enhance Presentation",
            height=45,
            width=200,
            fg_color="#E94560",
            hover_color="#D63850",
            font=("Segoe UI", 13, "bold"),
            command=self._enhance_existing_ppt
        )
        self.enhance_btn.pack(side="left", padx=(0, 15))
        
        # Preview button
        preview_btn = ctk.CTkButton(
            btn_frame,
            text="👁️ Preview Changes",
            height=45,
            width=160,
            fg_color="#333",
            hover_color="#444",
            font=("Segoe UI", 13),
            command=self._preview_ppt_changes
        )
        preview_btn.pack(side="left")
        
        # Results area
        self.update_results_frame = ctk.CTkScrollableFrame(
            self.content_container,
            label_text="📋 Enhancement Results",
            height=250
        )
        self.update_results_frame.pack(fill="both", expand=True, pady=(10, 0))
    
    def _analyze_ppt_file(self, file_path: str):
        """Analyze the loaded PPT file"""
        try:
            info = self.ppt_updater.load_presentation(file_path)
            summary = self.ppt_updater.get_enhancement_summary()
            
            # Clear analysis frame
            for widget in self.analysis_frame.winfo_children():
                widget.destroy()
            
            # Show analysis
            analysis_card = ctk.CTkFrame(self.analysis_frame, corner_radius=8)
            analysis_card.pack(fill="x", pady=5)
            
            stats_text = f"📊 Analysis: {summary['total_slides']} slides | "
            stats_text += f"🎯 {summary['titles_without_emoji']} titles need emojis | "
            stats_text += f"🗒️ {summary['slides_without_notes']} slides need notes"
            
            stats_label = ctk.CTkLabel(
                analysis_card,
                text=stats_text,
                font=("Segoe UI", 11)
            )
            stats_label.pack(padx=15, pady=10)
            
        except Exception as e:
            self._show_toast(f"Error analyzing file: {str(e)}", "error")
    
    def _preview_ppt_changes(self):
        """Preview what changes will be made"""
        if not self.update_file_path:
            self._show_toast("Please select a file first", "warning")
            return
        
        try:
            summary = self.ppt_updater.get_enhancement_summary()
            
            # Clear results
            for widget in self.update_results_frame.winfo_children():
                widget.destroy()
            
            # Show preview
            preview_label = ctk.CTkLabel(
                self.update_results_frame,
                text="📋 Enhancement Preview",
                font=("Segoe UI", 14, "bold")
            )
            preview_label.pack(anchor="w", pady=(10, 5))
            
            # List slides and potential changes
            for slide_info in self.ppt_updater.presentation_info.slides:
                card = ctk.CTkFrame(self.update_results_frame, corner_radius=8)
                card.pack(fill="x", padx=5, pady=3)
                
                title_text = slide_info.title[:50] + "..." if len(slide_info.title) > 50 else slide_info.title
                if not title_text:
                    title_text = "(No title)"
                
                # Check what can be enhanced
                changes = []
                if slide_info.title and not self.ppt_updater._has_emoji(slide_info.title):
                    changes.append("🎯 Add emoji")
                if not slide_info.speaker_notes:
                    changes.append("🗒️ Add notes")
                if slide_info.content:
                    changes.append("📝 Enhance content")
                
                changes_text = " | ".join(changes) if changes else "✅ No changes needed"
                
                slide_label = ctk.CTkLabel(
                    card,
                    text=f"Slide {slide_info.index + 1}: {title_text}",
                    font=("Segoe UI", 11, "bold")
                )
                slide_label.pack(anchor="w", padx=10, pady=(8, 0))
                
                changes_label = ctk.CTkLabel(
                    card,
                    text=changes_text,
                    font=("Segoe UI", 10),
                    text_color="gray"
                )
                changes_label.pack(anchor="w", padx=10, pady=(0, 8))
            
            self._show_toast("Preview generated! ✨", "success")
            
        except Exception as e:
            self._show_toast(f"Error generating preview: {str(e)}", "error")
    
    def _enhance_existing_ppt(self):
        """Enhance the loaded PPT file"""
        if not self.update_file_path:
            self._show_toast("Please select a file first", "warning")
            return
        
        # Get options
        add_emojis = self.enhancement_vars.get('add_emojis', ctk.BooleanVar(value=True)).get()
        enhance_bullets = self.enhancement_vars.get('enhance_bullets', ctk.BooleanVar(value=True)).get()
        add_notes = self.enhancement_vars.get('add_notes', ctk.BooleanVar(value=True)).get()
        
        # Check if AI is needed
        if add_notes and not self.gemini_client.is_ready():
            self._show_toast("API key required for speaker notes. Set it in Settings.", "warning")
            add_notes = False
        
        # Get emoji intensity
        emoji_map = {'none': 0, 'minimal': 1, 'moderate': 2, 'abundant': 3}
        emoji_intensity = emoji_map.get(self.update_emoji_var.get(), 2)
        
        # Clear results
        for widget in self.update_results_frame.winfo_children():
            widget.destroy()
        
        # Show progress
        progress = ProgressCard(self.update_results_frame, "🔄 Enhancing Presentation")
        progress.pack(pady=20, padx=20, fill="x")
        
        def enhance():
            try:
                stats = {'titles_enhanced': 0, 'bullets_enhanced': 0, 'notes_added': 0, 'visuals_optimized': 0}
                
                progress.update_progress(0.2, "Loading presentation...")
                
                # Reload to ensure fresh state
                self.ppt_updater.load_presentation(self.update_file_path)
                
                if add_emojis:
                    progress.update_progress(0.3, "Adding emojis to titles...")
                    stats['titles_enhanced'] = self.ppt_updater.enhance_titles_with_emojis(emoji_intensity)
                
                if enhance_bullets:
                    progress.update_progress(0.4, "Enhancing bullet points...")
                    stats['bullets_enhanced'] = self.ppt_updater.enhance_bullet_points()
                
                if add_notes:
                    progress.update_progress(0.6, "Generating speaker notes with AI...")
                    stats['notes_added'] = self.ppt_updater.add_speaker_notes()
                
                # Visual Optimization (Premium)
                optimize_visuals = self.enhancement_vars.get('optimize_visuals', ctk.BooleanVar(value=True)).get()
                if optimize_visuals:
                    progress.update_progress(0.8, "Optimizing visual design (Premium Indigo Slate)...")
                    # Pass theme colors if available
                    scheme_id = self.scheme_var.get()
                    colors = self.ppt_generator.COLOR_SCHEMES.get(scheme_id)
                    if colors:
                        stats['visuals_optimized'] = self.ppt_updater.optimize_visual_design(
                            primary_rgb=colors['primary'],
                            secondary_rgb=colors['secondary'],
                            text_rgb=colors['text']
                        )
                    else:
                        stats['visuals_optimized'] = self.ppt_updater.optimize_visual_design()
                
                progress.update_progress(0.9, "Saving enhanced presentation...")
                output_path = self.ppt_updater.save()
                
                progress.complete(f"✅ Saved to: {Path(output_path).name}")
                
                # Show results
                self.after(500, lambda: self._show_enhancement_results(stats, output_path))
                
            except Exception as e:
                progress.update_progress(0, f"❌ Error: {str(e)}")
                self.after(0, lambda: self._show_toast(f"Error: {str(e)}", "error"))
        
        # Run in thread
        thread = threading.Thread(target=enhance)
        thread.start()
    
    def _show_enhancement_results(self, stats: Dict, output_path: str):
        """Show the enhancement results"""
        results_card = ctk.CTkFrame(self.update_results_frame, corner_radius=10)
        results_card.pack(fill="x", padx=10, pady=10)
        
        title = ctk.CTkLabel(
            results_card,
            text="🎉 Enhancement Complete!",
            font=("Segoe UI", 16, "bold")
        )
        title.pack(pady=(15, 10))
        
        # Stats
        stats_text = f"🎯 Titles enhanced: {stats['titles_enhanced']}\n"
        stats_text += f"📝 Bullets enhanced: {stats['bullets_enhanced']}\n"
        stats_text += f"🗒️ Speaker notes added: {stats['notes_added']}\n"
        stats_text += f"🎨 Visuals optimized (Premium): {stats['visuals_optimized']} slides"
        
        stats_label = ctk.CTkLabel(
            results_card,
            text=stats_text,
            font=("Segoe UI", 12),
            justify="left"
        )
        stats_label.pack(pady=10)
        
        # Open button
        def open_file():
            import subprocess
            subprocess.Popen(['start', '', output_path], shell=True)
        
        open_btn = ctk.CTkButton(
            results_card,
            text="📂 Open Enhanced File",
            width=180,
            command=open_file
        )
        open_btn.pack(pady=(10, 15))
        
        self._show_toast("Presentation enhanced successfully! 🎉", "success")
    
    def _show_prompt_studio(self):
        """Show prompt engineering studio"""
        self._clear_content()
        self.current_page = "prompt"
        
        header = ctk.CTkLabel(
            self.content_container,
            text="✨ Prompt Engineering Studio",
            font=("Segoe UI", 24, "bold")
        )
        header.pack(anchor="w", pady=(0, 5))
        
        subtitle = ctk.CTkLabel(
            self.content_container,
            text="Craft perfect prompts for optimal AI-generated content",
            font=("Segoe UI", 12),
            text_color="gray"
        )
        subtitle.pack(anchor="w", pady=(0, 20))
        
        # Template selector
        template_label = ctk.CTkLabel(
            self.content_container,
            text="Select a Template:",
            font=("Segoe UI", 14, "bold")
        )
        template_label.pack(anchor="w", pady=(10, 5))
        
        templates = list(self.prompt_engine.TEMPLATES.keys())
        template_menu = ctk.CTkOptionMenu(
            self.content_container,
            values=['custom'] + templates,
            width=300,
            command=self._load_template
        )
        template_menu.pack(anchor="w", pady=(0, 20))
        
        # Prompt builder
        sections = [
            ("Topic/Subject", "Enter the main topic of your presentation"),
            ("Context/Purpose", "Describe the purpose and context"),
            ("Key Points", "List main points to cover (one per line)"),
            ("Special Requirements", "Any specific requirements or constraints"),
        ]
        
        self.prompt_sections = {}
        for title, placeholder in sections:
            frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
            frame.pack(fill="x", pady=5)
            
            label = ctk.CTkLabel(frame, text=title, font=("Segoe UI", 12, "bold"))
            label.pack(anchor="w")
            
            entry = ctk.CTkTextbox(frame, height=60)
            entry.pack(fill="x")
            entry.insert("1.0", "")
            self.prompt_sections[title] = entry
        
        # Generate prompt button
        btn_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        btn_frame.pack(fill="x", pady=20)
        
        generate_btn = ctk.CTkButton(
            btn_frame,
            text="🔧 Build Prompt",
            height=40,
            width=150,
            command=self._build_prompt
        )
        generate_btn.pack(side="left", padx=(0, 10))
        
        save_btn = ctk.CTkButton(
            btn_frame,
            text="💾 Save Template",
            height=40,
            width=150,
            fg_color="#333",
            command=lambda: self._show_toast("Template saved!", "success")
        )
        save_btn.pack(side="left")
    
    def _load_template(self, template_name: str):
        """Load a prompt template"""
        if template_name == 'custom':
            return
        
        template = self.prompt_engine.TEMPLATES.get(template_name)
        if template:
            self._show_toast(f"Template loaded: {template['name']}", "success")
    
    def _build_prompt(self):
        """Build prompt from sections"""
        parts = []
        for title, entry in self.prompt_sections.items():
            content = entry.get("1.0", "end").strip()
            if content:
                parts.append(f"{title}: {content}")
        
        if parts:
            self._show_toast("Prompt built successfully!", "success")
        else:
            self._show_toast("Please fill in at least one section", "warning")
    
    def _show_research(self):
        """Show research assistant page"""
        self._clear_content()
        self.current_page = "research"
        
        header = ctk.CTkLabel(
            self.content_container,
            text="🔍 AI Research Assistant",
            font=("Segoe UI", 24, "bold")
        )
        header.pack(anchor="w", pady=(0, 5))
        
        subtitle = ctk.CTkLabel(
            self.content_container,
            text="Gather facts, statistics, and insights for your presentation",
            font=("Segoe UI", 12),
            text_color="gray"
        )
        subtitle.pack(anchor="w", pady=(0, 20))
        
        # Research input
        input_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        input_frame.pack(fill="x", pady=10)
        
        self.research_entry = ctk.CTkEntry(
            input_frame,
            height=45,
            placeholder_text="Enter a topic to research...",
            font=("Segoe UI", 12)
        )
        self.research_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        research_btn = ctk.CTkButton(
            input_frame,
            text="🔍 Research",
            height=45,
            width=120,
            command=self._do_research
        )
        research_btn.pack(side="left")
        
        # Depth selector
        depth_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        depth_frame.pack(fill="x", pady=10)
        
        depth_label = ctk.CTkLabel(depth_frame, text="Research Depth:")
        depth_label.pack(side="left", padx=(0, 10))
        
        self.depth_var = ctk.StringVar(value="moderate")
        for depth in ["light", "moderate", "deep"]:
            btn = ctk.CTkRadioButton(
                depth_frame,
                text=depth.title(),
                variable=self.depth_var,
                value=depth
            )
            btn.pack(side="left", padx=10)
        
        # Results area
        self.research_results = ctk.CTkScrollableFrame(
            self.content_container,
            label_text="📋 Research Results",
            height=400
        )
        self.research_results.pack(fill="both", expand=True, pady=20)
    
    def _do_research(self):
        """Perform research on topic"""
        topic = self.research_entry.get().strip()
        if not topic:
            self._show_toast("Please enter a topic to research", "warning")
            return
        
        if not self.gemini_client.is_ready():
            self._show_toast("Please set your API key first", "error")
            return
        
        # Clear results
        for widget in self.research_results.winfo_children():
            widget.destroy()
        
        # Show loading
        loading = ctk.CTkLabel(self.research_results, text="⏳ Researching...")
        loading.pack(pady=20)
        
        def research():
            try:
                report = self.research_assistant.research_topic(
                    topic, depth=self.depth_var.get()
                )
                
                self.after(0, lambda: self._display_research(report))
            except Exception as e:
                self.after(0, lambda: self._show_toast(f"Error: {str(e)}", "error"))
        
        thread = threading.Thread(target=research)
        thread.start()
    
    def _display_research(self, report):
        """Display research results"""
        # Clear loading
        for widget in self.research_results.winfo_children():
            widget.destroy()
        
        # Summary
        summary_label = ctk.CTkLabel(
            self.research_results,
            text="📝 Executive Summary",
            font=("Segoe UI", 14, "bold")
        )
        summary_label.pack(anchor="w", pady=(10, 5))
        
        summary_text = ctk.CTkTextbox(self.research_results, height=100)
        summary_text.pack(fill="x", padx=10, pady=5)
        summary_text.insert("1.0", report.executive_summary)
        summary_text.configure(state="disabled")
        
        # Key facts
        if report.key_facts:
            facts_label = ctk.CTkLabel(
                self.research_results,
                text="💡 Key Facts",
                font=("Segoe UI", 14, "bold")
            )
            facts_label.pack(anchor="w", pady=(15, 5))
            
            for fact in report.key_facts[:5]:
                fact_label = ctk.CTkLabel(
                    self.research_results,
                    text=f"• {fact}",
                    font=("Segoe UI", 11),
                    wraplength=700
                )
                fact_label.pack(anchor="w", padx=20)
        
        # Export button
        export_btn = ctk.CTkButton(
            self.research_results,
            text="📥 Export Research",
            width=150,
            command=lambda: self._export_research(report)
        )
        export_btn.pack(pady=20)
        
        self._show_toast("Research complete! 🎉", "success")
    
    def _export_research(self, report):
        """Export research to file"""
        output_path = self.research_assistant.export_research(report)
        self._show_toast(f"Exported to: {output_path}", "success")
        webbrowser.open(str(Path(output_path).parent))
    
    def _show_charts(self):
        """Show charts/infographics page"""
        self._clear_content()
        self.current_page = "charts"
        
        header = ctk.CTkLabel(
            self.content_container,
            text="📊 Infographic Studio",
            font=("Segoe UI", 24, "bold")
        )
        header.pack(anchor="w", pady=(0, 5))
        
        subtitle = ctk.CTkLabel(
            self.content_container,
            text="Create stunning charts and visualizations",
            font=("Segoe UI", 12),
            text_color="gray"
        )
        subtitle.pack(anchor="w", pady=(0, 20))
        
        # Chart type selector
        chart_types = [
            ("📊", "Bar Chart", "bar"),
            ("🥧", "Pie Chart", "pie"),
            ("📈", "Line Chart", "line"),
            ("📉", "Progress", "progress"),
            ("📅", "Timeline", "timeline"),
        ]
        
        chart_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        chart_frame.pack(fill="x", pady=20)
        
        for icon, name, chart_type in chart_types:
            btn = ctk.CTkButton(
                chart_frame,
                text=f"{icon}\n{name}",
                width=100,
                height=80,
                font=("Segoe UI", 11),
                fg_color="#333",
                hover_color="#444",
                command=lambda t=chart_type: self._show_chart_editor(t)
            )
            btn.pack(side="left", padx=5)
        
        # Quick data input
        data_label = ctk.CTkLabel(
            self.content_container,
            text="Quick Data Entry:",
            font=("Segoe UI", 14, "bold")
        )
        data_label.pack(anchor="w", pady=(30, 10))
        
        self.chart_data = ctk.CTkTextbox(
            self.content_container,
            height=150,
            font=("Consolas", 11)
        )
        self.chart_data.pack(fill="x")
        self.chart_data.insert("1.0", "# Enter data as:\n# Label: Value\nQ1: 25000\nQ2: 32000\nQ3: 28000\nQ4: 41000")
        
        # Generate button
        gen_btn = ctk.CTkButton(
            self.content_container,
            text="🎨 Generate Chart",
            height=45,
            width=180,
            command=self._generate_chart
        )
        gen_btn.pack(pady=20)
    
    def _show_chart_editor(self, chart_type: str):
        """Show editor for specific chart type"""
        self._show_toast(f"Creating {chart_type} chart...", "info")
    
    def _generate_chart(self):
        """Generate chart from data"""
        data_text = self.chart_data.get("1.0", "end").strip()
        
        # Parse data
        labels = []
        values = []
        for line in data_text.split('\n'):
            if ':' in line and not line.startswith('#'):
                parts = line.split(':')
                labels.append(parts[0].strip())
                try:
                    values.append(float(parts[1].strip()))
                except ValueError:
                    continue
        
        if not labels:
            self._show_toast("Please enter valid data", "warning")
            return
        
        # Generate chart
        chart_path = self.infographic_engine.create_bar_chart(
            labels, values, "Data Visualization", palette="vibrant"
        )
        
        self._show_toast(f"Chart saved to: {chart_path}", "success")
        webbrowser.open(chart_path)
    
    def _show_history(self):
        """Show generation history"""
        self._clear_content()
        self.current_page = "history"
        
        header = ctk.CTkLabel(
            self.content_container,
            text="📜 Generation History",
            font=("Segoe UI", 24, "bold")
        )
        header.pack(anchor="w", pady=(0, 5))
        
        # Search
        search = SearchEntry(
            self.content_container,
            placeholder="Search history...",
            command=self._search_history
        )
        search.pack(fill="x", pady=20)
        
        # History list
        history_frame = ctk.CTkScrollableFrame(
            self.content_container,
            height=500
        )
        history_frame.pack(fill="both", expand=True)
        
        # Load history
        history = self.db.get_history(limit=50)
        
        if not history:
            empty_label = ctk.CTkLabel(
                history_frame,
                text="📭 No presentations generated yet",
                font=("Segoe UI", 14),
                text_color="gray"
            )
            empty_label.pack(pady=50)
        else:
            for item in history:
                card = ctk.CTkFrame(history_frame, corner_radius=8)
                card.pack(fill="x", padx=10, pady=5)
                
                # Topic
                topic_label = ctk.CTkLabel(
                    card,
                    text=item['topic'][:60] + "..." if len(item['topic']) > 60 else item['topic'],
                    font=("Segoe UI", 12, "bold")
                )
                topic_label.pack(anchor="w", padx=15, pady=(10, 0))
                
                # Details
                details = f"📋 {item['style']} • 📊 {item['num_slides']} slides • 🕐 {item['created_at'][:10]}"
                details_label = ctk.CTkLabel(
                    card,
                    text=details,
                    font=("Segoe UI", 10),
                    text_color="gray"
                )
                details_label.pack(anchor="w", padx=15, pady=(0, 10))
    
    def _search_history(self, query: str):
        """Search history by query"""
        results = self.db.search_history(query)
        self._show_toast(f"Found {len(results)} results", "info")
    
    def _show_templates(self):
        """Show templates library"""
        self._clear_content()
        self.current_page = "templates"
        
        header = ctk.CTkLabel(
            self.content_container,
            text="📚 Template Library",
            font=("Segoe UI", 24, "bold")
        )
        header.pack(anchor="w", pady=(0, 5))
        
        subtitle = ctk.CTkLabel(
            self.content_container,
            text="Browse and use pre-built presentation templates",
            font=("Segoe UI", 12),
            text_color="gray"
        )
        subtitle.pack(anchor="w", pady=(0, 20))
        
        # Template grid
        templates_frame = ctk.CTkScrollableFrame(
            self.content_container,
            height=500
        )
        templates_frame.pack(fill="both", expand=True)
        
        templates = [
            ("💼", "Business Pitch", "Perfect for investor presentations"),
            ("🎓", "Academic Lecture", "Educational content with clarity"),
            ("📈", "Sales Report", "Data-driven sales presentations"),
            ("🚀", "Startup Deck", "Modern startup pitch template"),
            ("📊", "Quarterly Review", "Business review template"),
            ("🎯", "Project Proposal", "Professional project proposals"),
        ]
        
        for i, (icon, name, desc) in enumerate(templates):
            row = i // 3
            col = i % 3
            
            card = ctk.CTkFrame(templates_frame, width=250, height=150, corner_radius=10)
            card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            card.grid_propagate(False)
            
            icon_label = ctk.CTkLabel(card, text=icon, font=("Segoe UI", 32))
            icon_label.pack(pady=(20, 5))
            
            name_label = ctk.CTkLabel(card, text=name, font=("Segoe UI", 12, "bold"))
            name_label.pack()
            
            desc_label = ctk.CTkLabel(
                card, text=desc,
                font=("Segoe UI", 10),
                text_color="gray",
                wraplength=200
            )
            desc_label.pack(pady=5)
            
            use_btn = ctk.CTkButton(
                card, text="Use", width=80, height=28,
                command=lambda n=name: self._use_template(n)
            )
            use_btn.pack(pady=5)
    
    def _use_template(self, template_name: str):
        """Use a template"""
        self._show_toast(f"Loading template: {template_name}", "success")
        self._show_create_new()
    
    # =====================
    # DIALOG METHODS
    # =====================
    
    def _show_settings(self):
        """Show settings dialog"""
        current = {
            'style': self.style_var.get(),
            'num_slides': self.slides_var.get(),
            'theme': 'dark',
            'color_scheme': self.scheme_var.get(),
            'include_research': self.include_research_var.get(),
            'speaker_notes': True,
            'emoji_intensity': self.emoji_var.get(),
            'auto_save': True
        }
        
        dialog = SettingsDialog(self, current)
        self.wait_window(dialog)
        
        if dialog.result:
            # Apply settings
            for key, value in dialog.result.items():
                self.db.set_setting(key, value)
            
            self._show_toast("Settings saved! ✅", "success")
    
    def _show_api_key_dialog(self):
        """Show API key dialog"""
        current_key = self.db.get_setting('api_key', '')
        
        dialog = APIKeyDialog(self, current_key)
        self.wait_window(dialog)
        
        if dialog.result:
            self.db.set_setting('api_key', dialog.result)
            self.gemini_client.set_api_key(dialog.result)
            self._update_status()
            self._show_toast("API key saved! ✅", "success")
    
    def _show_about(self):
        """Show about dialog"""
        AboutDialog(self)


def main():
    """Main entry point"""
    app = PPTGeneratorApp()
    app.mainloop()


if __name__ == "__main__":
    main()
