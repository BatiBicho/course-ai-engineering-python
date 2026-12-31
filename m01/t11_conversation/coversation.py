# Topic 11 - Conversation: keep history
# Consultorio dental: the model reminded just the history list

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

MODEL = "llama3.2:3b"

SYSTEM = "Eres la asistente del consultorio dental Sonrisa Sana. Se breve."
history = [{"role": "system", "content": SYSTEM}]


def send(messages):
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_tokens=80,
    )
    return response.choices[0].message.content


first = "Hola, mi nombre es Rosa Almonte"
history.append({"role": "user", "content": first})
text = send(history)
history.append({"role": "assistant", "content": text})
print("Paciente:", first)
print("Asistente:", text)


second = "Como me llamo?"
history.append({"role": "user", "content": second})
text = send(history)
history.append({"role": "assistant", "content": text})
print("\nPaciente:", second)
print("Asistente, con historial:", text)
print("Mensajes en el historial:", len(history))

without_history = [
    {"role": "system", "content": SYSTEM},
    {"role": "user", "content": second},
]
text = send(without_history)
print("\nAsistente, sin historial:", text)
print("Mensajes enviados:", len(without_history))
