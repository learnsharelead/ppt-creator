
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')

if not api_key:
    # Try to read from the user's settings file if env var is missing
    try:
        from core.database import get_db
        db = get_db()
        settings = db.get_all_settings()
        # The key might not be in settings table if it's in .env, but let's check
        print("Checking database for key...")
    except:
        pass

if not api_key:
    print("❌ No API Key found in environment variables.")
    # Prompt for key if running interactively, or just fail
    print("Please set GOOGLE_API_KEY in .env")
else:
    print(f"✅ Found API Key: {api_key[:8]}...")
    genai.configure(api_key=api_key)

    print("\n🔍 Listing Available Models:")
    try:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"- {m.name}")
    except Exception as e:
        print(f"❌ Error listing models: {e}")
