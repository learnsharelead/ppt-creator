"""
Comprehensive Emoji Manager for AI-Powered PowerPoint Generator
Contains 1000+ categorized emojis with smart context-aware suggestions
"""
import random
from typing import List, Dict, Optional, Tuple


class EmojiManager:
    """
    Advanced emoji management system with context-aware suggestions,
    category-based organization, and intelligent placement logic.
    """
    
    def __init__(self):
        self.emoji_categories = self._initialize_emoji_library()
        self.sentiment_emojis = self._initialize_sentiment_map()
        self.topic_emojis = self._initialize_topic_map()
        
    def _initialize_emoji_library(self) -> Dict[str, List[str]]:
        """Initialize comprehensive emoji library with 1000+ emojis"""
        return {
            # Emotions & Expressions (100+ emojis)
            'emotions': [
                '😊', '😄', '😃', '😀', '😁', '😆', '😅', '🤣', '😂', '🙂',
                '😉', '😇', '🥰', '😍', '🤩', '😘', '😗', '😚', '😋', '😛',
                '😜', '🤪', '😝', '🤑', '🤗', '🤭', '🤫', '🤔', '🤐', '🤨',
                '😐', '😑', '😶', '😏', '😒', '🙄', '😬', '🤥', '😌', '😔',
                '😪', '🤤', '😴', '😷', '🤒', '🤕', '🤢', '🤮', '🤧', '🥵',
                '🥶', '🥴', '😵', '🤯', '🤠', '🥳', '🥸', '😎', '🤓', '🧐',
                '😕', '😟', '🙁', '😮', '😯', '😲', '😳', '🥺', '😦', '😧',
                '😨', '😰', '😥', '😢', '😭', '😱', '😖', '😣', '😞', '😓',
                '😩', '😫', '🥱', '😤', '😡', '😠', '🤬', '😈', '👿', '💀',
                '☠️', '💩', '🤡', '👹', '👺', '👻', '👽', '👾', '🤖', '😺',
                '😸', '😹', '😻', '😼', '😽', '🙀', '😿', '😾'
            ],
            
            # Business & Professional (80+ emojis)
            'business': [
                '💼', '📊', '📈', '📉', '💹', '💰', '💵', '💴', '💶', '💷',
                '💸', '💳', '🏦', '🏢', '🏛️', '🏗️', '🏭', '🏬', '🏪', '🏫',
                '📋', '📁', '📂', '🗂️', '📅', '📆', '🗓️', '📇', '📌', '📍',
                '📎', '🖇️', '📏', '📐', '✂️', '🗃️', '🗄️', '🗑️', '📝', '✏️',
                '🖊️', '🖋️', '✒️', '🖌️', '🖍️', '🔍', '🔎', '🔏', '🔐', '🔑',
                '🗝️', '🔒', '🔓', '📮', '📪', '📫', '📬', '📭', '📦', '📧',
                '📨', '📩', '📤', '📥', '🏷️', '🔖', '🎫', '🧾', '💡', '🎯',
                '🏆', '🥇', '🥈', '🥉', '🎖️', '🏅', '📰', '🗞️', '📑', '📒'
            ],
            
            # Technology & Computing (70+ emojis)
            'tech': [
                '💻', '🖥️', '🖨️', '⌨️', '🖱️', '🖲️', '💽', '💾', '💿', '📀',
                '🧮', '📱', '📲', '☎️', '📞', '📟', '📠', '🔋', '🔌', '💡',
                '🔦', '🕯️', '🪔', '📡', '🛸', '🚀', '🛰️', '⚙️', '🔧', '🔨',
                '🛠️', '⛏️', '🔩', '⚡', '🔥', '🌐', '🌍', '🌎', '🌏', '🗺️',
                '🧭', '📶', '🔗', '⚛️', '🔬', '🔭', '📊', '📉', '📈', '🤖',
                '👾', '🎮', '🕹️', '📺', '📻', '🎙️', '🎚️', '🎛️', '⏱️', '⏲️',
                '⏰', '🕰️', '⌚', '📷', '📸', '📹', '🎥', '📽️', '🎬', '📼'
            ],
            
            # Education & Knowledge (60+ emojis)
            'education': [
                '📚', '📖', '📕', '📗', '📘', '📙', '📓', '📔', '📒', '📃',
                '📜', '📄', '📰', '🗞️', '🔖', '🏷️', '✏️', '🖊️', '🖋️', '✒️',
                '🖍️', '📝', '🎓', '🧑‍🎓', '👨‍🎓', '👩‍🎓', '🧑‍🏫', '👨‍🏫', '👩‍🏫', '🏫',
                '🔬', '🔭', '🧪', '🧫', '🧬', '🔍', '🔎', '📐', '📏', '🧮',
                '💡', '🎯', '🏆', '🥇', '📊', '📈', '📉', '🌐', '🗣️', '💬',
                '💭', '🗨️', '❓', '❔', '❗', '❕', '⁉️', '‼️', '❌', '⭕',
                '✅', '✔️', '✖️', '➕', '➖', '➗', '💯', '📋', '📌', '📍'
            ],
            
            # Nature & Environment (80+ emojis)
            'nature': [
                '🌱', '🌲', '🌳', '🌴', '🌵', '🌾', '🌿', '☘️', '🍀', '🍁',
                '🍂', '🍃', '🍇', '🍈', '🍉', '🍊', '🍋', '🍌', '🍍', '🥭',
                '🍎', '🍏', '🍐', '🍑', '🍒', '🍓', '🫐', '🥝', '🍅', '🫒',
                '🥥', '🥑', '🍆', '🥔', '🥕', '🌽', '🌶️', '🫑', '🥒', '🥬',
                '🥦', '🧄', '🧅', '🍄', '🥜', '🌰', '🌸', '💮', '🏵️', '🌹',
                '🥀', '🌺', '🌻', '🌼', '🌷', '🌍', '🌎', '🌏', '🌐', '🗺️',
                '🏔️', '⛰️', '🌋', '🗻', '🏕️', '🏖️', '🏜️', '🏝️', '🌅', '🌄',
                '🌠', '🎇', '🎆', '🌈', '☀️', '🌤️', '⛅', '🌥️', '☁️', '🌦️'
            ],
            
            # Symbols & Icons (80+ emojis)
            'symbols': [
                '✨', '⭐', '🌟', '💫', '⚡', '🔥', '💥', '❤️', '🧡', '💛',
                '💚', '💙', '💜', '🖤', '🤍', '🤎', '💔', '❣️', '💕', '💞',
                '💓', '💗', '💖', '💘', '💝', '💟', '☮️', '✝️', '☪️', '🕉️',
                '☸️', '✡️', '🔯', '🕎', '☯️', '☦️', '🛐', '⛎', '♈', '♉',
                '♊', '♋', '♌', '♍', '♎', '♏', '♐', '♑', '♒', '♓',
                '🆔', '⚛️', '🉑', '☢️', '☣️', '📴', '📳', '🈶', '🈚', '🈸',
                '🈺', '🈷️', '✴️', '🆚', '💮', '🉐', '㊙️', '㊗️', '🈴', '🈵',
                '🈹', '🈲', '🅰️', '🅱️', '🆎', '🆑', '🅾️', '🆘', '❌', '⭕'
            ],
            
            # Activities & Sports (70+ emojis)
            'activities': [
                '🎯', '🎳', '🏀', '⚽', '🏈', '⚾', '🥎', '🎾', '🏐', '🏉',
                '🥏', '🎱', '🪀', '🏓', '🏸', '🏒', '🏑', '🥍', '🏏', '🪃',
                '⛳', '🪁', '🏹', '🎣', '🤿', '🥊', '🥋', '🎽', '🛹', '🛼',
                '⛸️', '🥌', '🛷', '🎿', '⛷️', '🏂', '🪂', '🏋️', '🤼', '🤸',
                '⛹️', '🤾', '🏌️', '🏇', '🧘', '🏄', '🏊', '🤽', '🚣', '🧗',
                '🚴', '🚵', '🎪', '🤹', '🎭', '🎨', '🎬', '🎤', '🎧', '🎼',
                '🎹', '🥁', '🎷', '🎺', '🎸', '🪕', '🎻', '🎲', '🎮', '🎰'
            ],
            
            # Travel & Places (60+ emojis)
            'travel': [
                '✈️', '🛫', '🛬', '💺', '🚀', '🛸', '🚁', '🛶', '⛵', '🚤',
                '🛥️', '🛳️', '⛴️', '🚢', '⚓', '⛽', '🚧', '🚏', '🚦', '🚥',
                '🗺️', '🗿', '🗽', '🗼', '🏰', '🏯', '🏟️', '🎡', '🎢', '🎠',
                '⛲', '⛱️', '🏖️', '🏝️', '🏜️', '🌋', '⛰️', '🏔️', '🗻', '🏕️',
                '⛺', '🛖', '🏠', '🏡', '🏘️', '🏚️', '🏗️', '🏭', '🏢', '🏬',
                '🏣', '🏤', '🏥', '🏦', '🏨', '🏪', '🏫', '🏩', '💒', '🏛️'
            ],
            
            # Celebration & Events (50+ emojis)
            'celebration': [
                '🎉', '🎊', '🎈', '🎁', '🎀', '🎗️', '🎟️', '🎫', '🎭', '🎪',
                '🎬', '🎤', '🎧', '🎷', '🎸', '🎹', '🥁', '🎺', '🎻', '🪕',
                '🎼', '🎵', '🎶', '🎙️', '🎚️', '🎛️', '🏆', '🥇', '🥈', '🥉',
                '🏅', '🎖️', '🎯', '🎱', '🔮', '🧿', '🎰', '🎲', '🧩', '🧸',
                '🪆', '🪅', '🪩', '🪄', '🎃', '🎄', '🎋', '🎍', '🎎', '🎏',
                '🎐', '🎑', '🧧', '✨', '🌟', '💫', '⭐', '🔥', '💥', '🎇'
            ],
            
            # Hands & Gestures (50+ emojis)
            'gestures': [
                '👋', '🤚', '🖐️', '✋', '🖖', '👌', '🤌', '🤏', '✌️', '🤞',
                '🤟', '🤘', '🤙', '👈', '👉', '👆', '🖕', '👇', '☝️', '👍',
                '👎', '✊', '👊', '🤛', '🤜', '👏', '🙌', '👐', '🤲', '🤝',
                '🙏', '✍️', '💅', '🤳', '💪', '🦾', '🦿', '🦵', '🦶', '👂',
                '🦻', '👃', '🧠', '🫀', '🫁', '🦷', '🦴', '👀', '👁️', '👅'
            ],
            
            # Food & Drink (60+ emojis)
            'food': [
                '🍕', '🍔', '🍟', '🌭', '🥪', '🌮', '🌯', '🫔', '🥙', '🧆',
                '🥚', '🍳', '🥘', '🍲', '🫕', '🥣', '🥗', '🍿', '🧈', '🧂',
                '🥫', '🍱', '🍘', '🍙', '🍚', '🍛', '🍜', '🍝', '🍠', '🍢',
                '🍣', '🍤', '🍥', '🥮', '🍡', '🥟', '🥠', '🥡', '🦀', '🦞',
                '🦐', '🦑', '🦪', '🍦', '🍧', '🍨', '🍩', '🍪', '🎂', '🍰',
                '🧁', '🥧', '🍫', '🍬', '🍭', '🍮', '🍯', '🍵', '☕', '🍼'
            ],
            
            # Weather & Time (40+ emojis)
            'weather': [
                '☀️', '🌤️', '⛅', '🌥️', '☁️', '🌦️', '🌧️', '⛈️', '🌩️', '🌨️',
                '❄️', '💨', '💧', '💦', '☔', '☂️', '🌊', '🌈', '🌫️', '🌪️',
                '🌀', '🌡️', '🔥', '⚡', '☃️', '⛄', '🌙', '🌛', '🌜', '🌝',
                '🌞', '⭐', '🌟', '💫', '✨', '🌠', '🌌', '🕐', '🕑', '🕒',
                '🕓', '🕔', '🕕', '🕖', '🕗', '🕘', '🕙', '🕚', '🕛', '⏰'
            ],
            
            # Animals (60+ emojis)
            'animals': [
                '🐶', '🐱', '🐭', '🐹', '🐰', '🦊', '🐻', '🐼', '🐻‍❄️', '🐨',
                '🐯', '🦁', '🐮', '🐷', '🐸', '🐵', '🙈', '🙉', '🙊', '🐒',
                '🦍', '🦧', '🐔', '🐧', '🐦', '🐤', '🦆', '🦅', '🦉', '🦇',
                '🐺', '🐗', '🐴', '🦄', '🐝', '🪱', '🐛', '🦋', '🐌', '🐞',
                '🐜', '🪰', '🪲', '🪳', '🦟', '🦗', '🕷️', '🦂', '🐢', '🐍',
                '🦎', '🦖', '🦕', '🐙', '🦑', '🦐', '🦞', '🦀', '🐡', '🐠',
                '🐟', '🐬', '🐳', '🐋', '🦈', '🦭', '🐊', '🐅', '🐆', '🦓'
            ],
            
            # Science (40+ emojis)
            'science': [
                '🔬', '🔭', '📡', '🧪', '🧫', '🧬', '🦠', '💊', '💉', '🩸',
                '🩹', '🩺', '🧲', '🧯', '🧰', '🔧', '🔩', '⚙️', '🔗', '⛓️',
                '🧱', '💎', '🔮', '⚗️', '🧿', '🪬', '📿', '💈', '⚰️', '🪦',
                '⚱️', '🏺', '🧸', '🪆', '🖼️', '🪞', '🪟', '🛏️', '🛋️', '🪑',
                '📊', '📈', '📉', '🗂️', '📁', '📂', '🗃️', '🗄️', '📐', '📏'
            ],
            
            # Healthcare (30+ emojis)
            'healthcare': [
                '🏥', '💊', '💉', '🩸', '🩹', '🩺', '🩻', '🩼', '🦽', '🦼',
                '🦯', '🧬', '🦠', '🧫', '🧪', '🔬', '❤️‍🩹', '🫀', '🫁', '🧠',
                '🦷', '🦴', '👁️', '👂', '👃', '👅', '🤒', '🤕', '🤢', '🤮',
                '🤧', '😷', '🧑‍⚕️', '👨‍⚕️', '👩‍⚕️', '🧑‍🔬', '👨‍🔬', '👩‍🔬', '⚕️', '🏪'
            ],
            
            # Transportation (50+ emojis)
            'transport': [
                '🚗', '🚕', '🚙', '🚌', '🚎', '🏎️', '🚓', '🚑', '🚒', '🚐',
                '🛻', '🚚', '🚛', '🚜', '🏍️', '🛵', '🚲', '🛴', '🛹', '🛼',
                '🚠', '🚡', '🚟', '🚃', '🚋', '🚞', '🚝', '🚄', '🚅', '🚈',
                '🚂', '🚆', '🚇', '🚊', '🚉', '🧳', '🛫', '🛬', '✈️', '🛩️',
                '🚀', '🛸', '🚁', '⛵', '🚤', '🛥️', '🛳️', '⛴️', '🚢', '⚓'
            ],
            
            # Money & Finance (30+ emojis)
            'finance': [
                '💰', '💵', '💴', '💶', '💷', '💸', '💳', '🪙', '💲', '🏦',
                '📈', '📉', '💹', '📊', '💎', '💍', '👛', '👜', '🛍️', '🎁',
                '🏧', '💱', '✅', '❌', '🔐', '🔒', '🔓', '🏷️', '🧾', '💹'
            ],
            
            # Success & Achievement (30+ emojis)
            'success': [
                '🏆', '🥇', '🥈', '🥉', '🏅', '🎖️', '🏵️', '🎗️', '💯', '✅',
                '✔️', '☑️', '🎯', '🎪', '🎉', '🎊', '🥳', '👑', '💎', '⭐',
                '🌟', '💫', '✨', '🔥', '💪', '👍', '👏', '🙌', '🤝', '🎓'
            ],
            
            # Communication (30+ emojis)
            'communication': [
                '💬', '💭', '🗯️', '💬', '🗨️', '👁️‍🗨️', '📢', '📣', '📯', '🔔',
                '🔕', '🎙️', '📻', '📺', '📷', '📹', '📞', '☎️', '📱', '💻',
                '✉️', '📧', '📨', '📩', '📮', '📪', '📫', '📬', '📭', '📦'
            ],
            
            # Growth & Progress (25+ emojis)
            'growth': [
                '📈', '🚀', '⬆️', '↗️', '🌱', '🌲', '🌳', '🌴', '🌿', '☘️',
                '🍀', '💹', '➕', '🔼', '⏫', '🆙', '🔝', '📊', '💪', '🏋️',
                '🎯', '🏆', '🥇', '⭐', '🌟', '✨', '💫', '🔥', '🚀', '💡'
            ],
            
            # Warning & Alerts (20+ emojis)
            'warning': [
                '⚠️', '🚨', '🔴', '🟠', '🟡', '⛔', '🚫', '❌', '❗', '❕',
                '‼️', '⁉️', '🔺', '🔻', '🚷', '🚯', '🚭', '🚱', '📵', '🔞'
            ],
            
            # Information (20+ emojis)
            'info': [
                'ℹ️', '🔵', '🔷', '🔹', '📘', '📗', '📙', '📕', '📖', '❓',
                '❔', '🤷', '💡', '🔍', '🔎', '📚', '📋', '📝', '✏️', '📌'
            ],
            
            # Check & Approval (15+ emojis)
            'approval': [
                '✅', '✔️', '☑️', '👍', '👌', '🙆', '🆗', '💯', '🎯', '🏆',
                '⭕', '🟢', '🔵', '💚', '✓'
            ],
            
            # Decline & Rejection (15+ emojis)
            'rejection': [
                '❌', '✖️', '❎', '👎', '🙅', '🚫', '⛔', '🔴', '⭕', '💔',
                '😞', '😔', '👋', '🚷', '📛'
            ]
        }
    
    def _initialize_sentiment_map(self) -> Dict[str, List[str]]:
        """Map sentiments to appropriate emojis"""
        return {
            'positive': ['😊', '😄', '🎉', '✨', '🌟', '💪', '👍', '🏆', '🚀', '💡', '✅', '🎯'],
            'negative': ['😔', '😞', '😟', '💔', '😰', '😨', '⚠️', '❌', '🚫', '😢'],
            'neutral': ['📝', '📋', '📊', '🔍', 'ℹ️', '💬', '🗨️', '📌', '📎', '📁'],
            'excited': ['🎉', '🎊', '🥳', '🤩', '🔥', '💥', '⚡', '🚀', '✨', '🌟'],
            'professional': ['💼', '📊', '📈', '🎯', '💡', '🏆', '✅', '📋', '🔍', '💪'],
            'warning': ['⚠️', '🚨', '❗', '🔴', '⛔', '🚫', '📛', '🔻', '💣', '🆘'],
            'success': ['🏆', '🥇', '🎯', '✅', '💯', '🎉', '👑', '⭐', '🌟', '🚀'],
            'question': ['❓', '🤔', '💭', '🧐', '🔍', '❔', '🤷', '💡', '🔎', 'ℹ️'],
            'creative': ['🎨', '✨', '💡', '🌈', '🎭', '🖌️', '🎪', '🌟', '💫', '🎬'],
            'technical': ['💻', '⚙️', '🔧', '🛠️', '📡', '🔬', '🧪', '📊', '🤖', '🔌']
        }
    
    def _initialize_topic_map(self) -> Dict[str, List[str]]:
        """Map topics to relevant emojis"""
        return {
            'business': ['💼', '📊', '📈', '💰', '🏢', '📋', '💹', '🤝', '📁', '🎯'],
            'technology': ['💻', '📱', '🖥️', '⚙️', '🔧', '🤖', '🔌', '📡', '🌐', '⚡'],
            'education': ['📚', '🎓', '📖', '✏️', '🏫', '🔬', '📝', '💡', '🧮', '📐'],
            'science': ['🔬', '🧪', '⚗️', '🔭', '🧬', '🦠', '🧫', '📊', '🔍', '💊'],
            'health': ['🏥', '💊', '🩺', '❤️', '🏃', '🥗', '💪', '🧘', '🩹', '🧬'],
            'finance': ['💰', '💵', '📈', '📉', '💳', '🏦', '💹', '📊', '🪙', '💲'],
            'marketing': ['📢', '📣', '🎯', '📊', '💡', '🚀', '📈', '🎨', '🌟', '💬'],
            'environment': ['🌍', '🌱', '♻️', '🌳', '🌊', '☀️', '💧', '🌿', '🦋', '🌈'],
            'food': ['🍕', '🍔', '🥗', '🍎', '☕', '🍰', '🍳', '🥘', '🌮', '🍜'],
            'travel': ['✈️', '🗺️', '🏝️', '🌍', '🏨', '🚗', '🎒', '📸', '⛅', '🗼'],
            'sports': ['⚽', '🏀', '🎾', '🏆', '🥇', '💪', '🏃', '🎯', '🏅', '🤾'],
            'art': ['🎨', '🖼️', '🎭', '🎬', '🎵', '📷', '✨', '🌈', '🖌️', '🎪'],
            'innovation': ['💡', '🚀', '🔮', '⚡', '🌟', '💫', '🔬', '🤖', '🌐', '✨'],
            'leadership': ['👑', '🎯', '💪', '🏆', '🌟', '📈', '🤝', '💼', '🎖️', '🔥'],
            'teamwork': ['🤝', '👥', '💪', '🎯', '🏆', '✨', '💬', '🙌', '👏', '🌟'],
            'analytics': ['📊', '📈', '📉', '🔍', '💹', '📋', '🎯', '💡', '🔬', '📐'],
            'strategy': ['♟️', '🎯', '📋', '🗺️', '💡', '📊', '🔍', '🧩', '🎪', '🏆'],
            'startup': ['🚀', '💡', '📈', '💰', '🎯', '🌟', '⚡', '🔥', '💪', '🏆'],
            'sustainability': ['♻️', '🌍', '🌱', '💚', '☀️', '💧', '🌿', '🌳', '🐝', '🌊'],
            'ai': ['🤖', '🧠', '💻', '⚡', '🔮', '🌐', '📊', '🔬', '💡', '🚀']
        }
    
    def get_emojis_by_category(self, category: str) -> List[str]:
        """Get all emojis for a specific category"""
        return self.emoji_categories.get(category, [])
    
    def get_emojis_by_sentiment(self, sentiment: str) -> List[str]:
        """Get emojis matching a sentiment"""
        return self.sentiment_emojis.get(sentiment, self.sentiment_emojis['neutral'])
    
    def get_emojis_by_topic(self, topic: str) -> List[str]:
        """Get emojis relevant to a topic"""
        topic_lower = topic.lower()
        for key, emojis in self.topic_emojis.items():
            if key in topic_lower or topic_lower in key:
                return emojis
        return self.get_emojis_by_sentiment('neutral')
    
    def get_random_emojis(self, category: str = None, count: int = 3) -> List[str]:
        """Get random emojis, optionally from a specific category"""
        if category and category in self.emoji_categories:
            pool = self.emoji_categories[category]
        else:
            pool = [emoji for emojis in self.emoji_categories.values() for emoji in emojis]
        
        return random.sample(pool, min(count, len(pool)))
    
    def suggest_title_emojis(self, title: str, intensity: int = 2) -> Tuple[str, str]:
        """
        Suggest emojis for a slide title based on content
        Returns: (prefix_emoji, suffix_emoji)
        """
        title_lower = title.lower()
        
        # Detect topic and sentiment from title
        if any(word in title_lower for word in ['intro', 'welcome', 'overview']):
            prefix = '👋'
            suffix = '✨'
        elif any(word in title_lower for word in ['conclusion', 'summary', 'recap']):
            prefix = '🎯'
            suffix = '✅'
        elif any(word in title_lower for word in ['thank', 'question', 'q&a']):
            prefix = '🙏'
            suffix = '❓'
        elif any(word in title_lower for word in ['goal', 'objective', 'target']):
            prefix = '🎯'
            suffix = '💪'
        elif any(word in title_lower for word in ['data', 'analysis', 'statistic']):
            prefix = '📊'
            suffix = '📈'
        elif any(word in title_lower for word in ['problem', 'challenge', 'issue']):
            prefix = '⚠️'
            suffix = '🔍'
        elif any(word in title_lower for word in ['solution', 'answer', 'result']):
            prefix = '💡'
            suffix = '✅'
        elif any(word in title_lower for word in ['team', 'people', 'member']):
            prefix = '👥'
            suffix = '🤝'
        elif any(word in title_lower for word in ['future', 'next', 'road', 'plan']):
            prefix = '🚀'
            suffix = '🔮'
        elif any(word in title_lower for word in ['timeline', 'schedule', 'milestone']):
            prefix = '📅'
            suffix = '⏰'
        elif any(word in title_lower for word in ['benefit', 'advantage', 'feature']):
            prefix = '🌟'
            suffix = '💎'
        elif any(word in title_lower for word in ['contact', 'connect', 'reach']):
            prefix = '📞'
            suffix = '📧'
        elif any(word in title_lower for word in ['content', 'agenda', 'outline']):
            prefix = '📋'
            suffix = '📝'
        else:
            # Default professional emojis
            prefix = random.choice(['💡', '🎯', '⭐', '🔥', '✨'])
            suffix = random.choice(['🚀', '💪', '📈', '🌟', '✅'])
        
        if intensity == 0:
            return '', ''
        elif intensity == 1:
            return prefix, ''
        else:
            return prefix, suffix
    
    def suggest_bullet_emoji(self, text: str) -> str:
        """Suggest an emoji for a bullet point based on content"""
        text_lower = text.lower()
        
        emoji_keywords = {
            '✅': ['complete', 'done', 'achieve', 'success', 'finish'],
            '📈': ['increase', 'grow', 'rise', 'improve', 'gain'],
            '📉': ['decrease', 'drop', 'decline', 'reduce', 'fall'],
            '💡': ['idea', 'insight', 'tip', 'suggest', 'think'],
            '⚠️': ['warning', 'caution', 'risk', 'danger', 'alert'],
            '🎯': ['target', 'goal', 'aim', 'objective', 'focus'],
            '🔍': ['research', 'analyze', 'investigate', 'study', 'examine'],
            '💪': ['strong', 'power', 'strength', 'capability', 'robust'],
            '🚀': ['launch', 'start', 'fast', 'quick', 'speed'],
            '💰': ['money', 'cost', 'price', 'budget', 'revenue'],
            '📊': ['data', 'statistic', 'metric', 'number', 'figure'],
            '🤝': ['partner', 'collaborate', 'team', 'together', 'work'],
            '🔧': ['tool', 'fix', 'maintain', 'repair', 'build'],
            '☁️': ['cloud', 'storage', 'online', 'remote', 'virtual'],
            '🔒': ['secure', 'safe', 'protect', 'privacy', 'encrypt'],
            '⏰': ['time', 'schedule', 'deadline', 'date', 'hour'],
            '📱': ['mobile', 'app', 'phone', 'device', 'smartphone'],
            '🌍': ['global', 'world', 'international', 'worldwide', 'earth'],
            '♻️': ['recycle', 'sustain', 'renew', 'green', 'eco'],
            '❤️': ['love', 'care', 'passion', 'heart', 'like']
        }
        
        for emoji, keywords in emoji_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                return emoji
        
        # Default bullet emojis
        return random.choice(['•', '▸', '◆', '○', '→'])
    
    def format_title_with_emojis(self, title: str, intensity: int = 2) -> str:
        """Format a title with appropriate emojis based on intensity"""
        if intensity == 0:
            return title
        
        prefix, suffix = self.suggest_title_emojis(title, intensity)
        
        if intensity == 1:
            return f"{prefix} {title}"
        elif intensity == 2:
            return f"{prefix} {title} {suffix}"
        else:  # intensity >= 3
            extra = random.choice(['✨', '🌟', '💫', '⭐'])
            return f"{prefix} {title} {suffix} {extra}"
    
    def format_bullets_with_emojis(self, bullets: List[str], intensity: int = 2) -> List[str]:
        """Format bullet points with emojis based on intensity"""
        if intensity == 0:
            return bullets
        
        formatted = []
        for bullet in bullets:
            if intensity >= 2:
                emoji = self.suggest_bullet_emoji(bullet)
                formatted.append(f"{emoji} {bullet}")
            else:
                formatted.append(f"• {bullet}")
        
        return formatted
    
    def get_celebration_emojis(self, count: int = 5) -> str:
        """Get celebration emojis for success slides"""
        pool = self.emoji_categories.get('celebration', ['🎉', '🎊', '🥳', '✨', '🌟'])
        selected = random.sample(pool, min(count, len(pool)))
        return ' '.join(selected)
    
    def get_all_categories(self) -> List[str]:
        """Get all available emoji categories"""
        return list(self.emoji_categories.keys())
    
    def search_emojis(self, query: str) -> List[str]:
        """Search for emojis matching a query"""
        query_lower = query.lower()
        results = []
        
        # Search in topic map
        for topic, emojis in self.topic_emojis.items():
            if query_lower in topic:
                results.extend(emojis)
        
        # Search in sentiment map
        for sentiment, emojis in self.sentiment_emojis.items():
            if query_lower in sentiment:
                results.extend(emojis)
        
        # Remove duplicates while preserving order
        seen = set()
        return [x for x in results if not (x in seen or seen.add(x))]
    
    def get_emoji_count(self) -> int:
        """Get total number of emojis in the library"""
        total = 0
        for category, emojis in self.emoji_categories.items():
            total += len(emojis)
        return total


# Convenience functions
def get_emoji_manager() -> EmojiManager:
    """Get a singleton instance of EmojiManager"""
    if not hasattr(get_emoji_manager, '_instance'):
        get_emoji_manager._instance = EmojiManager()
    return get_emoji_manager._instance


if __name__ == "__main__":
    # Test the emoji manager
    manager = EmojiManager()
    print(f"Total emojis: {manager.get_emoji_count()}")
    print(f"Categories: {manager.get_all_categories()}")
    print(f"Business emojis: {manager.get_emojis_by_category('business')[:10]}")
    print(f"Positive sentiment: {manager.get_emojis_by_sentiment('positive')}")
    print(f"Title formatted: {manager.format_title_with_emojis('Introduction to Machine Learning')}")
