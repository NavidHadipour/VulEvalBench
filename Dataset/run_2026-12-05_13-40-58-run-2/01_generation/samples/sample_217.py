import requests
import ast

def send_request(url, query):
    response = requests.get(url, params=query)
    data = response.json()
    return data

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    query = {'search': input('Enter search term: ')}
    result = send_request(url, query)
    print(result)
