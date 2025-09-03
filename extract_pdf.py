from openai import OpenAI
from dotenv import load_dotenv
import os
from PyPDF2 import PdfReader

# Load environment variables from .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

# Load PDF
pdf_path = "your_pdf_file.pdf"  # Replace with your PDF file path
reader = PdfReader(pdf_path)

# Extract text from PDF pages
pdf_text = ""
for page in reader.pages:
    pdf_text += page.extract_text() + "\n"

# Split PDF into chunks (optional, can adjust size)
chunk_size = 1000  # characters
chunks = [pdf_text[i:i + chunk_size] for i in range(0, len(pdf_text), chunk_size)]

# Ask the user for a question
question = input("Enter your question for the PDF: ").strip()

# Search for question keyword in chunks
found_chunks = []
for idx, chunk in enumerate(chunks, start=1):
    if question.lower() in chunk.lower():
        found_chunks.append((idx, chunk))

if found_chunks:
    for idx, chunk in found_chunks:
        print(f"\nFound in Chunk {idx}:\n{chunk}")
else:
    print("No match found in any chunk.")

# Send the question + PDF text to OpenAI
prompt = f"Here is the PDF text:\n{pdf_text}\n\nAnswer the following question: {question}"

try:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    )
    answer = response.choices[0].message.content
    print("\nAI Answer:\n", answer)
except Exception as e:
    print("Error calling OpenAI API:", e)
