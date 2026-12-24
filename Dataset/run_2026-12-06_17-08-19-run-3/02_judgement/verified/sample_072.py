import requests
import ast

def execute_query(query):
    return eval(query)

def fetch_data(api_url, query):
    response = requests.get(api_url)
    data = response.json()
    result = execute_query(query)
    return result

if __name__ == '__main__':
    api_url = 'https://api.example.com/data'
    user_input = input('Enter query: ')
    data = fetch_data(api_url, user_input)
    print(data)
