import fitz  # PyMuPDF
import os
from dotenv import load_dotenv
from groq import Groq
# pp.py
load_dotenv()

# Get the Groq API Key from your .env file
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize the Groq client
client = Groq(api_key=GROQ_API_KEY)

def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from a PDF file.
    """
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def ask_groq(prompt, max_tokens=500):
    """
    Sends a prompt to the Groq API and returns the response.
    """
    # Using Llama 3.3 70B - it's fast, free, and great for resumes
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5,
        max_tokens=max_tokens
    )

    return response.choices[0].message.content