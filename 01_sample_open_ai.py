from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

result = client.responses.create(
    model="gpt-4.1-mini",
    input="What is the capital of France?"
)

print(result.output_text)