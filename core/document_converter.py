"""
Document to PowerPoint Converter
Converts PDF, Word, and text documents into presentations
"""
import os
import re
from pathlib import Path
from typing import Optional, List, Dict, Any, Union
from dataclasses import dataclass
import json


@dataclass
class DocumentSection:
    """Represents a section of a document"""
    title: str
    content: str
    level: int  # Heading level (1, 2, 3, etc.)
    page_number: int


@dataclass
class ParsedDocument:
    """Parsed document structure"""
    filename: str
    title: str
    sections: List[DocumentSection]
    total_pages: int
    word_count: int
    document_type: str


class DocumentConverter:
    """Converts various document formats to presentations"""
    
    SUPPORTED_FORMATS = ['.pdf', '.docx', '.doc', '.txt', '.md', '.html', '.rtf']
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the document converter"""
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')
        self.model = None
        self._initialized = False
        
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
            print(f"Error initializing document converter: {e}")
            self._initialized = False
    
    def is_ready(self) -> bool:
        """Check if ready"""
        return self._initialized
    
    def is_supported(self, file_path: str) -> bool:
        """Check if file format is supported"""
        ext = Path(file_path).suffix.lower()
        return ext in self.SUPPORTED_FORMATS
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF file"""
        try:
            import fitz  # PyMuPDF
            
            text = ""
            doc = fitz.open(file_path)
            
            for page in doc:
                text += page.get_text() + "\n\n"
            
            doc.close()
            return text.strip()
            
        except ImportError:
            # Fallback to pdfplumber
            try:
                import pdfplumber
                
                text = ""
                with pdfplumber.open(file_path) as pdf:
                    for page in pdf.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n\n"
                
                return text.strip()
                
            except ImportError:
                raise ImportError("Please install PyMuPDF or pdfplumber: pip install pymupdf pdfplumber")
    
    def extract_text_from_docx(self, file_path: str) -> str:
        """Extract text from Word document"""
        try:
            from docx import Document
            
            doc = Document(file_path)
            text = ""
            
            for para in doc.paragraphs:
                if para.style.name.startswith('Heading'):
                    level = para.style.name.replace('Heading ', '')
                    text += f"\n{'#' * int(level) if level.isdigit() else '#'} {para.text}\n"
                else:
                    text += para.text + "\n"
            
            return text.strip()
            
        except ImportError:
            raise ImportError("Please install python-docx: pip install python-docx")
    
    def extract_text_from_txt(self, file_path: str) -> str:
        """Extract text from plain text file"""
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    
    def extract_text_from_markdown(self, file_path: str) -> str:
        """Extract text from markdown file"""
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    
    def extract_text(self, file_path: str) -> str:
        """Extract text from any supported document"""
        ext = Path(file_path).suffix.lower()
        
        if ext == '.pdf':
            return self.extract_text_from_pdf(file_path)
        elif ext in ['.docx', '.doc']:
            return self.extract_text_from_docx(file_path)
        elif ext in ['.txt', '.md']:
            return self.extract_text_from_txt(file_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}")
    
    def parse_document(self, file_path: str) -> ParsedDocument:
        """Parse document into structured sections"""
        
        text = self.extract_text(file_path)
        filename = Path(file_path).name
        ext = Path(file_path).suffix.lower()
        
        # Split into sections based on headings
        sections = []
        current_section = None
        current_content = []
        current_level = 0
        
        lines = text.split('\n')
        
        for line in lines:
            # Check for markdown headings
            heading_match = re.match(r'^(#{1,6})\s+(.+)$', line)
            
            # Check for all-caps headings (common in documents)
            all_caps_heading = line.strip().isupper() and len(line.strip()) > 3 and len(line.strip()) < 100
            
            if heading_match:
                # Save previous section
                if current_section:
                    sections.append(DocumentSection(
                        title=current_section,
                        content='\n'.join(current_content).strip(),
                        level=current_level,
                        page_number=len(sections) + 1
                    ))
                
                current_level = len(heading_match.group(1))
                current_section = heading_match.group(2)
                current_content = []
                
            elif all_caps_heading:
                # Save previous section
                if current_section:
                    sections.append(DocumentSection(
                        title=current_section,
                        content='\n'.join(current_content).strip(),
                        level=current_level,
                        page_number=len(sections) + 1
                    ))
                
                current_level = 1
                current_section = line.strip().title()
                current_content = []
                
            else:
                current_content.append(line)
        
        # Add last section
        if current_section:
            sections.append(DocumentSection(
                title=current_section,
                content='\n'.join(current_content).strip(),
                level=current_level,
                page_number=len(sections) + 1
            ))
        
        # If no sections found, create one from the whole document
        if not sections:
            sections.append(DocumentSection(
                title="Document Content",
                content=text[:5000],  # Limit content
                level=1,
                page_number=1
            ))
        
        # Extract title from first heading or filename
        title = sections[0].title if sections else Path(file_path).stem
        
        return ParsedDocument(
            filename=filename,
            title=title,
            sections=sections,
            total_pages=len(sections),
            word_count=len(text.split()),
            document_type=ext
        )
    
    def convert_to_presentation_structure(
        self,
        document: ParsedDocument,
        num_slides: int = 10,
        style: str = 'professional'
    ) -> Dict[str, Any]:
        """Convert parsed document to presentation structure using AI"""
        
        if not self.is_ready():
            # Fallback: simple conversion without AI
            return self._simple_conversion(document, num_slides)
        
        # Prepare document summary for AI
        doc_summary = f"Title: {document.title}\n\n"
        for section in document.sections[:20]:  # Limit sections
            doc_summary += f"## {section.title}\n{section.content[:500]}...\n\n"
        
        try:
            prompt = f"""Convert this document into a {num_slides}-slide {style} presentation.

Document:
{doc_summary[:8000]}

Requirements:
1. Create a compelling title slide
2. Extract key points for each content slide
3. Use 3-5 bullet points per slide
4. Add speaker notes
5. End with a summary/conclusion slide

Return as JSON:
{{
    "title": "...",
    "subtitle": "...",
    "slides": [
        {{
            "title": "...",
            "content": ["point 1", "point 2", ...],
            "speaker_notes": "...",
            "slide_type": "content"
        }}
    ]
}}"""

            response = self.model.generate_content(prompt)
            
            # Extract JSON
            json_match = re.search(r'\{[\s\S]*\}', response.text)
            if json_match:
                return json.loads(json_match.group())
            
            return self._simple_conversion(document, num_slides)
            
        except Exception as e:
            print(f"AI conversion failed: {e}")
            return self._simple_conversion(document, num_slides)
    
    def _simple_conversion(
        self,
        document: ParsedDocument,
        num_slides: int
    ) -> Dict[str, Any]:
        """Simple conversion without AI"""
        
        slides = []
        
        # Title slide
        slides.append({
            'title': document.title,
            'content': [],
            'speaker_notes': f"Welcome to this presentation about {document.title}",
            'slide_type': 'title'
        })
        
        # Content slides from sections
        for section in document.sections[:num_slides - 2]:
            # Split content into bullet points
            content_lines = section.content.split('\n')
            bullet_points = []
            
            for line in content_lines:
                line = line.strip()
                if line and len(line) > 10 and len(line) < 200:
                    # Clean up line
                    line = re.sub(r'^[\-\*\•]\s*', '', line)
                    if line:
                        bullet_points.append(line)
            
            # Limit to 5 points
            bullet_points = bullet_points[:5]
            
            if bullet_points:
                slides.append({
                    'title': section.title,
                    'content': bullet_points,
                    'speaker_notes': f"This section covers {section.title}",
                    'slide_type': 'content'
                })
        
        # Conclusion slide
        slides.append({
            'title': 'Summary',
            'content': [
                f"Key topics from {document.title}",
                f"Covered {len(document.sections)} main sections",
                "Questions and Discussion"
            ],
            'speaker_notes': "Summarize the main points and open for questions.",
            'slide_type': 'summary'
        })
        
        return {
            'title': document.title,
            'subtitle': f"Based on {document.filename}",
            'slides': slides[:num_slides],
            'metadata': {
                'source_document': document.filename,
                'word_count': document.word_count,
                'sections_count': len(document.sections)
            }
        }
    
    def convert_file(
        self,
        file_path: str,
        num_slides: int = 10,
        style: str = 'professional'
    ) -> Dict[str, Any]:
        """Main method to convert a file to presentation structure"""
        
        if not self.is_supported(file_path):
            raise ValueError(f"Unsupported file format. Supported: {self.SUPPORTED_FORMATS}")
        
        # Parse document
        document = self.parse_document(file_path)
        
        # Convert to presentation
        presentation = self.convert_to_presentation_structure(document, num_slides, style)
        
        return presentation


class URLToPresentation:
    """Convert web pages to presentations"""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize URL converter"""
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')
        self.model = None
        self._initialized = False
        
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
            print(f"Error initializing URL converter: {e}")
            self._initialized = False
    
    def fetch_webpage(self, url: str) -> str:
        """Fetch and extract text from webpage"""
        try:
            import requests
            from bs4 import BeautifulSoup
            
            response = requests.get(url, timeout=30, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove scripts and styles
            for element in soup(['script', 'style', 'nav', 'footer', 'header']):
                element.decompose()
            
            # Get text
            text = soup.get_text(separator='\n', strip=True)
            
            # Get title
            title = soup.title.string if soup.title else "Web Content"
            
            return f"# {title}\n\n{text}"
            
        except ImportError:
            raise ImportError("Please install requests and beautifulsoup4: pip install requests beautifulsoup4")
    
    def convert_url_to_presentation(
        self,
        url: str,
        num_slides: int = 10,
        style: str = 'professional'
    ) -> Dict[str, Any]:
        """Convert URL content to presentation"""
        
        if not self._initialized:
            raise ValueError("URL converter not initialized")
        
        # Fetch content
        content = self.fetch_webpage(url)
        
        try:
            prompt = f"""Create a {num_slides}-slide {style} presentation from this web content:

URL: {url}
Content (excerpt):
{content[:6000]}

Create an engaging presentation that captures the key information.

Return as JSON:
{{
    "title": "...",
    "subtitle": "...",
    "slides": [
        {{
            "title": "...",
            "content": ["..."],
            "speaker_notes": "...",
            "slide_type": "content"
        }}
    ]
}}"""

            response = self.model.generate_content(prompt)
            
            json_match = re.search(r'\{[\s\S]*\}', response.text)
            if json_match:
                return json.loads(json_match.group())
            
            return {}
            
        except Exception as e:
            print(f"Error converting URL: {e}")
            return {}


# Convenience functions
def get_document_converter(api_key: Optional[str] = None) -> DocumentConverter:
    """Get singleton document converter instance"""
    if not hasattr(get_document_converter, '_instance'):
        get_document_converter._instance = DocumentConverter(api_key)
    return get_document_converter._instance


def get_url_converter(api_key: Optional[str] = None) -> URLToPresentation:
    """Get singleton URL converter instance"""
    if not hasattr(get_url_converter, '_instance'):
        get_url_converter._instance = URLToPresentation(api_key)
    return get_url_converter._instance
