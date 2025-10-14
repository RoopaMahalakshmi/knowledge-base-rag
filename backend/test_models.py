# test_models.py
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('GEMINI_API_KEY')
if not api_key:
    print("❌ GEMINI_API_KEY not found")
else:
    genai.configure(api_key=api_key)
    print("✅ API Key configured")
    
    try:
        models = genai.list_models()
        print("📋 Available models:")
        for model in models:
            if 'generateContent' in model.supported_generation_methods:
                print(f"  ✅ {model.name} - {model.display_name}")
            else:
                print(f"  ❌ {model.name} - {model.display_name} (no generateContent)")
    except Exception as e:
        print(f"❌ Error listing models: {e}")