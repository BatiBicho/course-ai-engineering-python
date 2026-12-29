# topic 1: what us generative AI and what can it do?
# three real tasks about comment of a pharmacy

import ollama

MODEL = "llama3.2:3b"

comment = (
    "I bought a jarabe for my cough in the pharmacy 'Los pinos', "
    "The pharmacist attended me very quackly and explained how to use the jarabe, "
    "but the jarabe was more expensive than other pharmacies."
)


def ask(task):
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": task + "\n\n" + comment}],
        options={"num_predict": 80}
    )
    return response.message.content


resume = ask("Resume the comment in one phrase.")
felling = ask(
    "say just one word: positive, negative or mixed about the comment.")
product = ask("what product bought? just the name of the product.")

print("Resume: ", resume)
print("Felling: ", felling)
print("Product: ", product)
