from google import genai
import dotenv

dotenv.load_dotenv()

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Explain how AI works in a few words",
)

print(f"\nResponse:")
print(response)