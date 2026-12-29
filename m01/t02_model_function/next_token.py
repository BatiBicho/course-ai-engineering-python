# topic 2 how works a model the next toekn
# a phrase in school of ingles, alargada token poor token

import ollama

MODEL = "llama3.2:3b"

text = "en la escuela de inges, la clase de los sabados empieza a las"


print("Frase inicial: ", text)

for step in range(1, 9):
    response = ollama.generate(
        model=MODEL,
        prompt=text,
        raw=True,
        options={"num_predict": 1, "temperature": 0},
    )
    token = response.response
    text = text + token
    print(f"Step {step}: el modelo eligio <<{token}>>")

print("Frase final: ", text)
