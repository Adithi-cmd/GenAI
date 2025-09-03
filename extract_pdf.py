from PyPDF2 import PdfReader
from openai import OpenAI

# 1️⃣ OpenAI client with your secret key
client = OpenAI(api_key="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")  # <-- your real secret key

# 2️⃣ Extract PDF text
pdf_path = "sample_pdf.pdf"
reader = PdfReader(pdf_path)
text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"

# 3️⃣ Chunk the text
chunk_size = 500  # characters
chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

# 4️⃣ Keyword search
keyword = input("Enter a word to search in the PDF: ").strip()
found = False
for i, c in enumerate(chunks):
    if keyword.lower() in c.lower():
        print(f"\nFound in Chunk {i+1}:\n{c}\n")
        found = True
if not found:
    print("No match found in any chunk.")

# 5️⃣ Ask AI a question
question = "Summarize the PDF"
context = " ".join(chunks[:3])  # use first 3 chunks as context
prompt = f"Use this text to answer:\n\n{context}\n\nQuestion: {question}\nAnswer:"

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": prompt}]
)

print("\n--- AI Answer ---")
print(response.choices[0].message.content)
