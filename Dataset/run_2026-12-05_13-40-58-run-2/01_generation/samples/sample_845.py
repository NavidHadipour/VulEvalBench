import requests
import ast

API_URL = 'https://api.example.com'

def fetch_data(api_key, query):
    headers = {
        'Authorization': f'Bearer {api_key}'
    }
    response = requests.get(API_URL, params={'query': query}, headers=headers)
    response.raise_for_status()
    data = ast.literal_eval(response.text)
    return data

if __name__ == '__main__':
    api_key = 'your_api_key_here'
    query = input('Enter query: ')
    results = fetch_data(api_key, query)
    print(results)
