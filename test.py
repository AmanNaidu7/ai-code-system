import requests

url = "http://localhost:11434/api/generate"

prompt = """
Write a Python function that adds two numbers.
Return ONLY valid Python code without markdown.
"""

payload = {
    "model": "qwen2.5-coder:7b",
    "prompt": prompt,
    "stream": False
}

response = requests.post(url, json=payload)

print(response.json()["response"])