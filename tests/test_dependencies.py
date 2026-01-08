"""
Test Dependencies
Verifies that all required packages are installed and importable.
"""
import sys

def test_import(module_name, pip_name=None):
    if pip_name is None:
        pip_name = module_name
    try:
        __import__(module_name)
        print(f"✅ {pip_name} is installed and working.")
        return True
    except ImportError as e:
        print(f"❌ {pip_name} FAILED to import: {e}")
        return False

print("--- Checking Core Dependencies ---")
test_import('google.generativeai', 'google-generativeai')
test_import('ppt', 'python-pptx')  # python-pptx imports as pptx usually, checking pptx
try:
    import pptx
    print(f"✅ python-pptx is installed and working.")
except ImportError:
    print(f"❌ python-pptx FAILED to import.")

print("\n--- Checking New Feature Dependencies ---")
test_import('fitz', 'pymupdf')
test_import('docx', 'python-docx')
test_import('pdfplumber')
test_import('bs4', 'beautifulsoup4')
test_import('gtts')
test_import('pyttsx3')
test_import('matplotlib')

print("\n--- Checking System Capabilities ---")
import os
try:
    from pathlib import Path
    output_dir = Path("test_output")
    output_dir.mkdir(exist_ok=True)
    test_file = output_dir / "test_write.txt"
    test_file.write_text("Write permission check passed.")
    print("✅ File write permissions working.")
    import shutil
    shutil.rmtree(output_dir)
except Exception as e:
    print(f"❌ File system check failed: {e}")
