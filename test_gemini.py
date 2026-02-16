import os
from google import genai

client = genai.Client(api_key="AIzaSyCwDiwJ3_xlJy38P-5ciqUUBbt6YDDgerI")

try:
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents="Say hello, Gemini is working!"
    )

    print("✅ Gemini working!")
    print(response.text)

except Exception as e:
    print("❌ Gemini Error")
    print(e)