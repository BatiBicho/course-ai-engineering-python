# Topic 7 - How practicae: real AI in yout machine
# Review environment: ollama, models y packages.

import json
import importlib.util
import urllib.request

URL = "http://localhost:11434/api/tags"

print("1. Ollama is on?")
try:
    with urllib.request.urlopen(URL, timeout=5) as r:
        data = json.load(r)
    print("  Ollama is running.")
    for model in data["models"]:
        print("  Model installed:", model["name"])
except OSError:
    print("  No response. Open ollama y try again.")

print("2. Python packages installed?")
for package in ["openai", "ollama", "dotenv"]:
    if importlib.util.find_spec(package):
        print("  OK -", package)
    else:
        print("  N/A -", package, " - installed with pip")
