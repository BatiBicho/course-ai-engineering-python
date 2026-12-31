# Topic 9 - Request anatomy of AI
# Ideas for a barkery store: model, messages and limit tokens.

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

MODEL = "llama3.2:3b"

question = "Dame tres ideas cortar en una sola linea para vender mas pan en la tarde."

messages = [
    {"role": "user", "content": question},
]

response = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    max_tokens=120
)

text = response.choices[0].message.content

print("Pregunta:", question)
print("Respuesta:")
print(text)

print("Modelo que respondio:", response.model)
print("Tokens de entrada:", response.usage.prompt_tokens)
print("Tokens de salida:", response.usage.completion_tokens)
print("Motivo de parada:", response.choices[0].finish_reason)
