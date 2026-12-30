# Topic 8 - Ollama local models
# Ollama native API: response, time and tokens.

import ollama

MODEL = "llama3.2:1b"

question = "En una frase: que es un puerto en una computadora?"

response = ollama.chat(
    model=MODEL,
    messages=[{"role": "user", "content": question}],
    options={"num_predict": 80}
)
print("Question:", question)
print("Response:", response.message.content)

seconds = response.total_duration / 1_000_000_000
print(f"Total time: {seconds:.1f} segundos")
print("Tokens:", response.eval_count)
