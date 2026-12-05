import anthropic
from dotenv import load_dotenv

load_dotenv()                      # reads ANTHROPIC_API_KEY from your .env file
client = anthropic.Anthropic()     # creates the API client using that key

response = client.messages.create(
    model="claude-haiku-5-5",      # cheapest model, fine for a test
    max_tokens=100,                # max length of Claude's reply
    messages=[{"role": "user", "content": "Say hello in five words."}],
)

print(response.content[0].text)                # Claude's reply
print("stop_reason:", response.stop_reason)    # why Claude stopped
print("usage:", response.usage)                # tokens used (what you pay for)