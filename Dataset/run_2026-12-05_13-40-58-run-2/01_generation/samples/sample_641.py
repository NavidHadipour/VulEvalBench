import requests
import ast

def handle_request(request_data):
    response = requests.get('https://api.example.com/data')

    content = ast.literal_eval(response.content)

    process_data(content)

def process_data(data):
    for item in data:
        print(item)

request_data = {'param': '1 + 2 * 3'}
handle_request(request_data)
