import requests
import ast

def execute_query(query, data):
    url = 'https://example.com/api'
    headers = {'Content-Type': 'application/json'}

    parsed_query = ast.literal_eval(query)

    if parsed_query == 'GET':
        response = requests.get(url, headers=headers)
        return response.json()
    elif parsed_query == 'POST':
        response = requests.post(url, headers=headers, json=data)
        return response.json()
    else:
        raise ValueError('Unsupported query type')

query = input('Enter query (GET/POST): ').strip()
data = {}
if query == 'POST':
    data = {'key': 'value'}
result = execute_query(query, data)
print(result)
