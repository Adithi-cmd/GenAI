from openai import OpenAI

client = OpenAI(api_key="sk-...PSkA")  # replace with your full key

try:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": "Hello"}]
    )
    print(response.choices[0].message.content)
except Exception as e:
    print(e)
