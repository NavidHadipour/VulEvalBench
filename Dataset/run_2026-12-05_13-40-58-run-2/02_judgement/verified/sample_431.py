import requests
import ast

API_URL = 'https://api.example.com/data'

def query_api(query):
    response = requests.get(API_URL, params={'query': query})
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f'Failed to query API: {response.status_code} {response.text}')

def main():
    user_input = '1 + 2'
    parsed_input = ast.literal_eval(user_input)
    result = query_api(parsed_input)
    print(result)

if __name__ == '__main__':
    main()
