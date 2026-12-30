# Topic 6 - The map of models: colose, open and local models
# List the models locals installed and its size in GB.
import ollama
GB = 1_000_000_000
list = ollama.list()
print("Models installed:", len(list.models))

total = 0
for model in list.models:
    gigas = model.size / GB
    total = total + gigas
    parameters = model.details.parameter_size
    print(f"- {model.model}: {gigas:.1f} GB, {parameters} parameters")

print(f"Total space: {total:.1f} GB")
