import requests
import ast

BASE_URL = 'http://example.com/api'

def fetch_data(endpoint, query):
    response = requests.get(f'{BASE_URL}/{endpoint}', params=query)
    return response.json()

def process_data(data, query):
    for key, value in query.items():
        eval(f'data[{key}] = value')
    return data

if __name__ == '__main__':
    endpoint = input('Enter endpoint: ')
    query = {'key': input('Enter value: ')}
    data = fetch_data(endpoint, query)
    result = process_data(data, query)
    print(result)
