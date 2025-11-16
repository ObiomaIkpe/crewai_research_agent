import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

# Configure the API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("❌ GEMINI_API_KEY not found in environment")
    exit(1)

print(f"Using API key: {api_key[:15]}...\n")

genai.configure(api_key=api_key)

print("=" * 60)
print("Available Gemini Models for Content Generation:")
print("=" * 60)

try:
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            print(f"\n✅ Model Name: {model.name}")
            print(f"   Display Name: {model.display_name}")
            print(f"   Supported Methods: {model.supported_generation_methods}")
except Exception as e:
    print(f"❌ Error listing models: {e}")
    print("\nTrying alternative method...\n")
    
    # Alternative: Try to connect directly
    try:
        import requests
        url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            print("Available models:")
            for model in data.get('models', []):
                if 'generateContent' in model.get('supportedGenerationMethods', []):
                    print(f"  - {model['name']}")
        else:
            print(f"Error: {response.status_code}")
            print(response.text)
    except Exception as e2:
        print(f"❌ Alternative method also failed: {e2}")

print("\n" + "=" * 60)