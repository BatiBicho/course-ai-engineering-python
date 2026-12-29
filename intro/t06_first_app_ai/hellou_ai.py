# Intro first app with AI
# a barbar want a greetin for customers.

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

question = "write two phrases of welcome for a barber shop 'el buen corte'"

response = client.chat.completions.create(
    model="llama3.2:3b",
    messages=[{"role": "user", "content": question}],
    max_tokens=150,
)

print("Message for the baber shop: ")
print(response.choices[0].message.content)
