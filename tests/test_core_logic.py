"""
Test Core Logic
Verifies the logic of the new core modules.
"""
import os
import sys
import json
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from core.image_generator import ImageGenerator
from core.language_manager import LanguageManager
from core.narration_generator import NarrationGenerator
from core.document_converter import DocumentConverter, URLToPresentation
from core.infographic_engine import InfographicEngine

output_dir = Path("tests/output")
output_dir.mkdir(parents=True, exist_ok=True)

def test_language_manager():
    print("\n--- Testing Language Manager ---")
    lm = LanguageManager(api_key="dummy_key")
    
    # Check languages
    langs = lm.get_language_names()
    print(f"Loaded {len(langs)} supported languages.")
    
    if "English (English)" in langs[0]:
        print("✅ Language list sanity check passed.")
    else:
        print("❌ Language list looks unexpected.")
        
    # Check RTL detection
    if lm.is_rtl('ar') and not lm.is_rtl('en'):
        print("✅ RTL detection working.")
    else:
        print("❌ RTL detection failed.")

def test_document_converter():
    print("\n--- Testing Document Converter ---")
    dc = DocumentConverter(api_key="dummy_key")
    
    # Create a dummy text file
    dummy_file = output_dir / "test.txt"
    dummy_content = """# Title of Presentation
    
    ## Section 1
    - Point A
    - Point B
    
    ## Section 2
    This is a paragraph content.
    """
    dummy_file.write_text(dummy_content, encoding='utf-8')
    
    document = dc.parse_document(str(dummy_file))
    print(f"Parsed {len(document.sections)} sections from text file.")
    
    if len(document.sections) >= 2:
        print("✅ Document parsing logic working.")
    else:
        print("❌ Document parsing failed to find sections.")

def test_infographic_engine():
    print("\n--- Testing Infographic Engine ---")
    engine = InfographicEngine()
    
    # Test Bar Chart Logic
    try:
        fig = engine.create_bar_chart(
            labels=['A', 'B', 'C'],
            values=[10, 20, 30],
            title="Test Chart",
            x_label="X",
            y_label="Y",
            color_scheme='blue'
        )
        print("✅ Bar chart object created successfully.")
    except Exception as e:
        print(f"❌ Bar chart creation failed: {e}")

def test_narration_generator():
    print("\n--- Testing Narration Generator ---")
    ng = NarrationGenerator(api_key="dummy_key")
    
    voices = ng.get_voices()
    if 'professional_male' in voices:
        print(f"✅ Voice profiles loaded ({len(voices)} available).")
    else:
        print("❌ Voice profiles missing.")
        
    # Test simple script generation (fallback logic)
    script = ng._simple_script(
        title="Test Slide",
        content=["Point 1", "Point 2"],
        notes="Some notes"
    )
    if "Test Slide" in script:
        print("✅ Script generation logic working.")
    else:
        print("❌ Script generation logic failed.")

def test_image_generator():
    print("\n--- Testing Image Generator ---")
    ig = ImageGenerator(api_key="dummy_key")
    
    prompt = ig.generate_image_prompt("Artificial Intelligence", style="tech")
    if "tech" in prompt.lower() and "Artificial Intelligence" in prompt:
        print("✅ Image prompt construction working.")
    else:
        print("❌ Image prompt construction failed.")

if __name__ == "__main__":
    test_language_manager()
    test_document_converter()
    test_infographic_engine()
    test_narration_generator()
    test_image_generator()
