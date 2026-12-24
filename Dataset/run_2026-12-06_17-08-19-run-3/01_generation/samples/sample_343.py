import requests
import ast

def parse_config(data):
    return ast.literal_eval(data)

def update_settings(settings):
    config = parse_config(settings)
    response = requests.post('http://example.com/api/update', json=config)
    return response

if __name__ == '__main__':
    settings = input('Enter settings: ')
    result = update_settings(settings)
    print(result.text)
