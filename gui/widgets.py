"""
Custom widgets for the PowerPoint Generator GUI
"""
import customtkinter as ctk
from typing import Callable, Optional, List, Dict
import threading


class LoadingSpinner(ctk.CTkFrame):
    """Animated loading spinner"""
    
    def __init__(self, parent, size: int = 40, **kwargs):
        super().__init__(parent, **kwargs)
        self.size = size
        self.is_spinning = False
        self.angle = 0
        
        self.label = ctk.CTkLabel(
            self, text="⏳",
            font=("Segoe UI", size)
        )
        self.label.pack()
    
    def start(self):
        self.is_spinning = True
        self._animate()
    
    def stop(self):
        self.is_spinning = False
        self.label.configure(text="✅")
    
    def _animate(self):
        if not self.is_spinning:
            return
        
        frames = ['⏳', '⌛']
        self.angle = (self.angle + 1) % 2
        self.label.configure(text=frames[self.angle])
        self.after(500, self._animate)


class ProgressCard(ctk.CTkFrame):
    """Card showing generation progress"""
    
    def __init__(self, parent, title: str = "Generating...", **kwargs):
        super().__init__(parent, **kwargs)
        
        self.configure(corner_radius=10, border_width=1)
        
        # Title
        self.title_label = ctk.CTkLabel(
            self, text=title,
            font=("Segoe UI", 14, "bold")
        )
        self.title_label.pack(pady=(15, 10))
        
        # Status
        self.status_label = ctk.CTkLabel(
            self, text="Initializing...",
            font=("Segoe UI", 11),
            text_color="gray"
        )
        self.status_label.pack(pady=5)
        
        # Progress bar
        self.progress = ctk.CTkProgressBar(self, width=250)
        self.progress.pack(pady=10)
        self.progress.set(0)
        
        # Percentage
        self.percent_label = ctk.CTkLabel(
            self, text="0%",
            font=("Segoe UI", 11)
        )
        self.percent_label.pack(pady=(0, 15))
    
    def update_progress(self, value: float, status: str = None):
        """Update progress (0.0 to 1.0)"""
        self.progress.set(value)
        self.percent_label.configure(text=f"{int(value * 100)}%")
        if status:
            self.status_label.configure(text=status)
    
    def complete(self, message: str = "Complete!"):
        self.progress.set(1)
        self.percent_label.configure(text="100%")
        self.status_label.configure(text=message, text_color="green")


class EmojiPicker(ctk.CTkToplevel):
    """Emoji picker popup"""
    
    EMOJI_CATEGORIES = {
        'Smileys': ['😊', '😄', '😎', '🤩', '😇', '🥳', '🤗', '😍', '🙂', '😏'],
        'Gestures': ['👍', '👏', '🙌', '💪', '🤝', '👋', '✋', '🤞', '👌', '✌️'],
        'Objects': ['💡', '🎯', '🚀', '💼', '📊', '📈', '🏆', '💎', '⭐', '🔥'],
        'Symbols': ['✨', '❤️', '✅', '⚡', '🔔', '💬', '📌', '🏷️', '🔍', '💯'],
        'Nature': ['🌟', '🌈', '☀️', '🌱', '🌍', '💧', '🌸', '🍀', '🌻', '🦋'],
    }
    
    def __init__(self, parent, callback: Callable):
        super().__init__(parent)
        self.callback = callback
        
        self.title("Pick Emoji")
        self.geometry("350x300")
        self.resizable(False, False)
        self.transient(parent)
        
        # Create tabs for categories
        tabview = ctk.CTkTabview(self, width=330, height=250)
        tabview.pack(pady=10, padx=10)
        
        for category, emojis in self.EMOJI_CATEGORIES.items():
            tab = tabview.add(category)
            self._create_emoji_grid(tab, emojis)
    
    def _create_emoji_grid(self, parent, emojis: List[str]):
        for i, emoji in enumerate(emojis):
            row = i // 5
            col = i % 5
            btn = ctk.CTkButton(
                parent, text=emoji, width=50, height=50,
                font=("Segoe UI", 20),
                fg_color="transparent",
                hover_color="#333",
                command=lambda e=emoji: self._select(e)
            )
            btn.grid(row=row, column=col, padx=2, pady=2)
    
    def _select(self, emoji: str):
        self.callback(emoji)
        self.destroy()


class SlidePreviewCard(ctk.CTkFrame):
    """Card for previewing a slide"""
    
    def __init__(self, parent, slide_num: int, title: str, content: List[str], **kwargs):
        super().__init__(parent, **kwargs)
        
        self.configure(corner_radius=8, border_width=1)
        
        # Slide number
        num_label = ctk.CTkLabel(
            self, text=f"Slide {slide_num}",
            font=("Segoe UI", 10),
            text_color="gray"
        )
        num_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        # Title
        title_label = ctk.CTkLabel(
            self, text=title,
            font=("Segoe UI", 12, "bold"),
            wraplength=250
        )
        title_label.pack(anchor="w", padx=10, pady=5)
        
        # Content preview
        preview = content[:3] if len(content) > 3 else content
        content_text = '\n'.join([f"• {c[:40]}..." if len(c) > 40 else f"• {c}" for c in preview])
        
        content_label = ctk.CTkLabel(
            self, text=content_text,
            font=("Segoe UI", 10),
            justify="left",
            text_color="gray"
        )
        content_label.pack(anchor="w", padx=10, pady=(0, 10))


class FeatureCard(ctk.CTkFrame):
    """Clickable feature card for sidebar"""
    
    def __init__(
        self,
        parent,
        icon: str,
        title: str,
        description: str,
        command: Callable = None,
        **kwargs
    ):
        super().__init__(parent, **kwargs)
        
        self.command = command
        self.configure(corner_radius=8, cursor="hand2")
        
        # Bind click
        self.bind("<Button-1>", self._on_click)
        
        # Icon
        icon_label = ctk.CTkLabel(
            self, text=icon,
            font=("Segoe UI", 28)
        )
        icon_label.pack(pady=(15, 5))
        icon_label.bind("<Button-1>", self._on_click)
        
        # Title
        title_label = ctk.CTkLabel(
            self, text=title,
            font=("Segoe UI", 13, "bold")
        )
        title_label.pack(pady=2)
        title_label.bind("<Button-1>", self._on_click)
        
        # Description
        desc_label = ctk.CTkLabel(
            self, text=description,
            font=("Segoe UI", 10),
            text_color="gray"
        )
        desc_label.pack(pady=(0, 15))
        desc_label.bind("<Button-1>", self._on_click)
    
    def _on_click(self, event=None):
        if self.command:
            self.command()


class StyleSelector(ctk.CTkFrame):
    """Visual style selector with preview colors"""
    
    STYLES = {
        'professional': ('#003366', '#0066CC', '💼'),
        'creative': ('#FF6B6B', '#4ECDC4', '🎨'),
        'academic': ('#2C3E50', '#3498DB', '🎓'),
        'business': ('#1A1A2E', '#E94560', '📊'),
        'minimalist': ('#2D3436', '#DFE6E9', '⚪'),
        'tech': ('#6C5CE7', '#00CEC9', '💻'),
        'vibrant': ('#FF9F43', '#A3CB38', '🌈'),
        'dark': ('#1E272E', '#FF6B81', '🌙')
    }
    
    def __init__(self, parent, callback: Callable = None, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.callback = callback
        self.selected = 'professional'
        self.buttons = {}
        
        # Create style buttons
        for i, (style, (color1, color2, icon)) in enumerate(self.STYLES.items()):
            row = i // 4
            col = i % 4
            
            btn = ctk.CTkButton(
                self,
                text=f"{icon}\n{style.title()}",
                width=90, height=70,
                fg_color=color1,
                hover_color=color2,
                font=("Segoe UI", 10),
                command=lambda s=style: self._select(s)
            )
            btn.grid(row=row, column=col, padx=5, pady=5)
            self.buttons[style] = btn
    
    def _select(self, style: str):
        self.selected = style
        if self.callback:
            self.callback(style)
    
    def get_selected(self) -> str:
        return self.selected


class SearchEntry(ctk.CTkFrame):
    """Search entry with icon"""
    
    def __init__(
        self,
        parent,
        placeholder: str = "Search...",
        command: Callable = None,
        **kwargs
    ):
        super().__init__(parent, **kwargs)
        
        self.command = command
        
        # Search icon
        icon = ctk.CTkLabel(self, text="🔍", font=("Segoe UI", 14))
        icon.pack(side="left", padx=(10, 5))
        
        # Entry
        self.entry = ctk.CTkEntry(
            self,
            placeholder_text=placeholder,
            border_width=0,
            height=35
        )
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        # Bind enter key
        self.entry.bind("<Return>", self._on_search)
    
    def _on_search(self, event=None):
        if self.command:
            self.command(self.entry.get())
    
    def get(self) -> str:
        return self.entry.get()
    
    def clear(self):
        self.entry.delete(0, "end")


class StatCard(ctk.CTkFrame):
    """Statistics display card"""
    
    def __init__(
        self,
        parent,
        value: str,
        label: str,
        icon: str = "",
        **kwargs
    ):
        super().__init__(parent, **kwargs)
        
        self.configure(corner_radius=10)
        
        # Icon and value
        top_frame = ctk.CTkFrame(self, fg_color="transparent")
        top_frame.pack(pady=(15, 5))
        
        if icon:
            icon_label = ctk.CTkLabel(top_frame, text=icon, font=("Segoe UI", 20))
            icon_label.pack(side="left", padx=5)
        
        value_label = ctk.CTkLabel(
            top_frame, text=value,
            font=("Segoe UI", 28, "bold")
        )
        value_label.pack(side="left")
        
        # Label
        label_label = ctk.CTkLabel(
            self, text=label,
            font=("Segoe UI", 11),
            text_color="gray"
        )
        label_label.pack(pady=(0, 15))


class ToastNotification(ctk.CTkFrame):
    """Toast notification popup"""
    
    def __init__(
        self,
        parent,
        message: str,
        type: str = "info",  # info, success, warning, error
        duration: int = 3000
    ):
        super().__init__(parent)
        
        # Colors based on type
        colors = {
            'info': ('#3B82F6', 'ℹ️'),
            'success': ('#10B981', '✅'),
            'warning': ('#F59E0B', '⚠️'),
            'error': ('#EF4444', '❌')
        }
        color, icon = colors.get(type, colors['info'])
        
        self.configure(fg_color=color, corner_radius=8)
        
        # Content
        content = ctk.CTkLabel(
            self, text=f"{icon} {message}",
            font=("Segoe UI", 12),
            text_color="white"
        )
        content.pack(padx=20, pady=10)
        
        # Auto-destroy
        self.after(duration, self.destroy)
