import requests

def fetch(url):
    return requests.get(url, timeout=(5, 10))

print(fetch("https://google.com").status_code)

# Новый код (имитация)