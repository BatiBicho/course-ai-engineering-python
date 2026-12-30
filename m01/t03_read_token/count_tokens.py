# Topic 3 - Tokens: how a model read the text
# Count the real tokens of several texts of a company of 'guaguas'

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
MODEL = "llama3.2:3b"


def count_tokens(text):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": text}],
        max_tokens=1
    )
    return response.usage.total_tokens


base = count_tokens("")

texts = [
    "La guagua sale de Santiago a las seis",
    "The bus leaves Santiago at six",
    "Telefono 8095550123",
    "🚌",
    "otorrinolaringologo",
]

print("Marcas internas de cada mensaje: ", base, "tokens")
for text in texts:
    tokens = count_tokens(text) - base
    print(f"{tokens:>2} tokens | {len(text):>2} caracteres | {text}")
