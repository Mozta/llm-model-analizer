from openai import OpenAI
import dotenv

dotenv.load_dotenv()

client = OpenAI()

response = client.responses.create(
    model="gpt-5.2",
    input="Explain how AI works in a few words"
)

print(response.output_text)