# extract_pdf.py

from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Get API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

# Example: ask a question about a PDF (replace this with your PDF-processing logic)
question = input("Enter your question for the PDF: ").strip()

# Prompt setup (example)
prompt = f"Summarize the following PDF content based on the question: {question}"

try:
    # Make the API call
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    )

    # Print the AI response
    print("\nAI Response:")
    print(response.choices[0].message.content)

except Exception as e:
    print(f"Error: {e}")
