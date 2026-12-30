# Topic 4 - Context Window
# The data hide in the bitacora of a mechanical garage

import ollama

MODEL = "llama3.2:3b"

data = "Dato importante: la clave del alamacen del taller es MOTOR-4471."
relleno = "hoy se reviso un motor y se cambio el aceite. "
bitacora = data + "\n" + relleno * 120
question = "Cual es la clave del almacen del taller? Responde solo la clave."

messages = [
    {"role": "user", "content": bitacora + "\n\n" + question},
]

for window in [512, 8192]:
    r = ollama.chat(
        model=MODEL,
        messages=messages,
        options={"num_ctx": window, "num_predict": 20},
    )
    print("Ventana de", window, "tokens")
    print(" Tokens que leyo:", r.prompt_eval_count)
    print(" Respuesta:", r.message.content)
