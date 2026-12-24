import requests
import ast

OPERATIONS = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
    'divide': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
}

def calculate(operation, x, y):
    return OPERATIONS[operation](x, y)

response = requests.get('http://example.com/api/calculate', params={'operation': 'add', 'x': 5, 'y': 3})
result = calculate(response.json()['operation'], response.json()['x'], response.json()['y'])
print(result)
