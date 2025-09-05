from dotenv import load_dotenv
import os
import google.genai as genai
from fastapi import FastAPI, Body

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

app = FastAPI()

client = genai.Client(api_key = api_key)

# use try catch here
@app.post("/generate")
def generate_description(
  keywords: str = Body(..., embed=True),
  style: str = Body("Epic", embed=True),
  length: str = Body("Short", embed=True)
):
  prompt = f"""
    Write a {length.lower()} {style.lower()} description.
    Use these keywords {keywords}.
    Make it vivid, creative and engaging.
  """
  
  response = client.models.generate_content(
    model="gemini-1.5-flash",
    contents=prompt
  )
  
  return {"description": response.text.strip()}
