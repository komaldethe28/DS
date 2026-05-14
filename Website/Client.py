import requests

data = {
    'a': 10,
    'b': 20
}

response = requests.post(
    'http://127.0.0.1:5000/add',
    json=data
)

result = response.json()

print(result['result'])