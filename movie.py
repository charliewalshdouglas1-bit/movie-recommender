from google import genai

client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents="my favourite movie is platoon, recommend 5 other films i might like",
)

print(response.text)