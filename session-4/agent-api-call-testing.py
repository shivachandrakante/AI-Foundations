from google import genai
from dotenv import load_dotenv
import os 


load_dotenv()
API_KEY = os.environ.get("API_KEY")

client = genai.Client(api_key=API_KEY)

try:
    respose = client.models.generate_content(model="gemini-3.5-flash",contents="Explain me pythin in 30 words")
    print(respose.text)
except Exception as e:
    print(f" Exception message {e}")