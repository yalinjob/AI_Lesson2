from google import genai

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client(api_key="AIzaSyBOvxQjkwgIDaFcVPhs9AjjlZSQKI6M8Og")

response = client.models.generate_content(
    model="gemini-2.5-flash", contents="what is the capital of France ? "
)
print(response.text)