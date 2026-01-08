"""
Database Manager for PowerPoint Generator
Handles templates, history, and saved prompts using SQLite
"""
import sqlite3
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime
import json


class DatabaseManager:
    """SQLite database manager for application data"""
    
    def __init__(self, db_path: str = None):
        """Initialize database connection"""
        if db_path is None:
            data_dir = Path(__file__).parent.parent / 'data'
            data_dir.mkdir(parents=True, exist_ok=True)
            db_path = str(data_dir / 'ppt_generator.db')
        
        self.db_path = db_path
        self._init_database()
    
    def _get_connection(self) -> sqlite3.Connection:
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def _init_database(self):
        """Initialize database tables"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Templates table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS templates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                style TEXT NOT NULL,
                content TEXT NOT NULL,
                color_scheme TEXT DEFAULT 'corporate_blue',
                emoji_intensity INTEGER DEFAULT 2,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # History table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                prompt TEXT,
                enhanced_prompt TEXT,
                filename TEXT,
                style TEXT,
                num_slides INTEGER,
                color_scheme TEXT,
                emoji_intensity INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Saved prompts library
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS saved_prompts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                prompt_text TEXT NOT NULL,
                category TEXT DEFAULT 'general',
                description TEXT,
                tags TEXT,
                use_count INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # User settings
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Research cache
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS research_cache (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                research_data TEXT NOT NULL,
                depth TEXT DEFAULT 'moderate',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    # Template operations
    def save_template(
        self,
        name: str,
        style: str,
        content: Dict,
        color_scheme: str = 'corporate_blue',
        emoji_intensity: int = 2
    ) -> int:
        """Save a presentation template"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO templates (name, style, content, color_scheme, emoji_intensity)
            VALUES (?, ?, ?, ?, ?)
        ''', (name, style, json.dumps(content), color_scheme, emoji_intensity))
        
        template_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return template_id
    
    def get_templates(self, style: str = None) -> List[Dict]:
        """Get all templates, optionally filtered by style"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        if style:
            cursor.execute('SELECT * FROM templates WHERE style = ? ORDER BY updated_at DESC', (style,))
        else:
            cursor.execute('SELECT * FROM templates ORDER BY updated_at DESC')
        
        templates = []
        for row in cursor.fetchall():
            template = dict(row)
            template['content'] = json.loads(template['content'])
            templates.append(template)
        
        conn.close()
        return templates
    
    def get_template(self, template_id: int) -> Optional[Dict]:
        """Get a specific template by ID"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM templates WHERE id = ?', (template_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            template = dict(row)
            template['content'] = json.loads(template['content'])
            return template
        return None
    
    def delete_template(self, template_id: int):
        """Delete a template"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM templates WHERE id = ?', (template_id,))
        conn.commit()
        conn.close()
    
    # History operations
    def add_history(
        self,
        topic: str,
        prompt: str = '',
        enhanced_prompt: str = '',
        filename: str = '',
        style: str = 'professional',
        num_slides: int = 10,
        color_scheme: str = 'corporate_blue',
        emoji_intensity: int = 2
    ) -> int:
        """Add entry to generation history"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO history (topic, prompt, enhanced_prompt, filename, style, num_slides, color_scheme, emoji_intensity)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (topic, prompt, enhanced_prompt, filename, style, num_slides, color_scheme, emoji_intensity))
        
        history_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return history_id
    
    def get_history(self, limit: int = 50) -> List[Dict]:
        """Get recent generation history"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM history ORDER BY created_at DESC LIMIT ?
        ''', (limit,))
        
        history = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return history
    
    def search_history(self, query: str) -> List[Dict]:
        """Search history by topic"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM history WHERE topic LIKE ? ORDER BY created_at DESC
        ''', (f'%{query}%',))
        
        history = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return history
    
    def clear_history(self):
        """Clear all history"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM history')
        conn.commit()
        conn.close()
    
    # Saved prompts operations
    def save_prompt(
        self,
        title: str,
        prompt_text: str,
        category: str = 'general',
        description: str = '',
        tags: List[str] = None
    ) -> int:
        """Save a prompt to the library"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        tags_str = ','.join(tags) if tags else ''
        
        cursor.execute('''
            INSERT INTO saved_prompts (title, prompt_text, category, description, tags)
            VALUES (?, ?, ?, ?, ?)
        ''', (title, prompt_text, category, description, tags_str))
        
        prompt_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return prompt_id
    
    def get_prompts(self, category: str = None) -> List[Dict]:
        """Get saved prompts, optionally filtered by category"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        if category:
            cursor.execute('''
                SELECT * FROM saved_prompts WHERE category = ? ORDER BY use_count DESC, updated_at DESC
            ''', (category,))
        else:
            cursor.execute('SELECT * FROM saved_prompts ORDER BY use_count DESC, updated_at DESC')
        
        prompts = []
        for row in cursor.fetchall():
            prompt = dict(row)
            prompt['tags'] = prompt['tags'].split(',') if prompt['tags'] else []
            prompts.append(prompt)
        
        conn.close()
        return prompts
    
    def increment_prompt_usage(self, prompt_id: int):
        """Increment usage count for a prompt"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE saved_prompts SET use_count = use_count + 1, updated_at = ? WHERE id = ?
        ''', (datetime.now().isoformat(), prompt_id))
        conn.commit()
        conn.close()
    
    def delete_prompt(self, prompt_id: int):
        """Delete a saved prompt"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM saved_prompts WHERE id = ?', (prompt_id,))
        conn.commit()
        conn.close()
    
    # Settings operations
    def get_setting(self, key: str, default: Any = None) -> Any:
        """Get a setting value"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT value FROM settings WHERE key = ?', (key,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            try:
                return json.loads(row['value'])
            except json.JSONDecodeError:
                return row['value']
        return default
    
    def set_setting(self, key: str, value: Any):
        """Set a setting value"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        value_str = json.dumps(value) if not isinstance(value, str) else value
        
        cursor.execute('''
            INSERT OR REPLACE INTO settings (key, value, updated_at)
            VALUES (?, ?, ?)
        ''', (key, value_str, datetime.now().isoformat()))
        
        conn.commit()
        conn.commit()
        conn.close()
    
    def save_setting(self, key: str, value: Any):
        """Save a setting value (alias for set_setting)"""
        self.set_setting(key, value)
    
    def get_all_settings(self) -> Dict[str, Any]:
        """Get all settings"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT key, value FROM settings')
        
        settings = {}
        for row in cursor.fetchall():
            try:
                settings[row['key']] = json.loads(row['value'])
            except json.JSONDecodeError:
                settings[row['key']] = row['value']
        
        conn.close()
        return settings
    
    # Statistics
    def get_statistics(self) -> Dict[str, Any]:
        """Get usage statistics"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        stats = {}
        
        cursor.execute('SELECT COUNT(*) as count FROM history')
        stats['total_presentations'] = cursor.fetchone()['count']
        
        cursor.execute('SELECT COUNT(*) as count FROM templates')
        stats['total_templates'] = cursor.fetchone()['count']
        
        cursor.execute('SELECT COUNT(*) as count FROM saved_prompts')
        stats['total_prompts'] = cursor.fetchone()['count']
        
        cursor.execute('''
            SELECT style, COUNT(*) as count FROM history GROUP BY style ORDER BY count DESC LIMIT 5
        ''')
        stats['popular_styles'] = [dict(row) for row in cursor.fetchall()]
        
        conn.close()
        return stats


# Convenience function
def get_db() -> DatabaseManager:
    """Get singleton database instance"""
    if not hasattr(get_db, '_instance'):
        get_db._instance = DatabaseManager()
    return get_db._instance
