from google import genai

client = genai.Client(http_options={"timeout": 90000})

interaction = client.interactions.create(
    model="gemini-3.5-flash",
    input="What is the capital of France?",
    generation_config={"thinking_level": "low"}
)

print(interaction.output_text)