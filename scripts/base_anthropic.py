from anthropic import Anthropic
import dotenv

dotenv.load_dotenv()

client = Anthropic()

response = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Explain how AI works in a few words"}]
)

print(f"\nResponse:")
print(response.content[0].text)
