import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

def ask_ollama(prompt: str) -> str:
    payload = {"model": MODEL, "prompt": prompt}
    response = requests.post(OLLAMA_URL, json=payload, stream=True)

    reply = ""
    for line in response.iter_lines():
        if line:
            try:
                obj = json.loads(line.decode("utf-8"))
                msg = obj.get("response", "")
                print(msg, end="", flush=True)  # streaming print
                reply += msg
            except json.JSONDecodeError:
                continue
    print("\n")
    return reply
