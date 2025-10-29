from google import genai

command = "who is indira gandhi" 

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client(api_key= "AIzaSyC_R97e6wDs_wC0D9fL-VXs0cOipQZrhok")

response = client.models.generate_content(
    model="gemini-2.5-flash", contents=command + "explain in 5 lines. each line should be short,complete sentence")
print(response.text)
