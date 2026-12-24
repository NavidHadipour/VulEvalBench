import requests
import ast

def process_request(url, data):
    response = requests.post(url, json=data)
    return ast.literal_eval(response.text)
