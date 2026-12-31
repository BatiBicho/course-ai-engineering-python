# Topic 10 - Messages roles: system, user and assistant
# Beauty saloon: the same question with diffets system.

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

MODEL = "llama3.2:3b"

question = "Tiene cita para alisado el sabado en la tarde?"
data = "Horarios libres el sabado: 2:00 p.m. y 4:00 p.m. Ofrece los dos"

formal = (
    "Eres la recepcionista del salon Bella Esencia. "
    "Habla siempre de usted, nunca de tu, con un tono formal"
)

amigable = (
    "Eres la recepcionista del salon Bella Esencia. "
    "Habla siempre de tu, nunca de usted, en una frase amigable."
)


def ask(system, question):
    messages = [
        {"role": "system", "content": system + " " + data},
        {"role": "user", "content": question},
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_tokens=120,
    )
    return response.choices[0].message.content


print("Clienta:", question)
print("\nEstilo formal:")
print(ask(formal, question))
print("\nEstilo amigable:")
print(ask(amigable, question))
