# Topic 5 - Reasoning Model
# An offe 3x2 of the supermarket: a reasoning model and other does not reason

import time
import ollama

MODELS = ["qwen3:4b", "llama3.2:3b"]

problem = (
    "En el supermercado, los jugos estan en oferta 3x2 "
    "por cada tres juegos, pagas solo dos. Cada jugo cuesta 60 pesos. "
    "Cuanto pagas por 7 jugos? Responde con el total."
)

for model in MODELS:
    start_time = time.time()
    r = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": problem}],
        options={"num_predict": 4000},
    )
    seconds = time.time() - start_time
    print("Modelo:", model)
    if r.message.thinking:
        print("Razonamiento:", r.message.thinking[:300], "...")
    print("Respuesta:", r.message.content[-250:])
    print(f"Tokens escritos: {r.eval_count} - Tiempo: {seconds:.1f} s")
    print("-" * 40)
