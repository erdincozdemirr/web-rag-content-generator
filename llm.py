import requests

def call_local_llm(prompt: str, model: str = "llama3"):
    res = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": prompt, "stream": False}
    )
    return res.json()["response"]
