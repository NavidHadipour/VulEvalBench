import requests
import sqlite3
def client_query(query):
    params = {'user': 'john_doe', 'password': 'secret123', 'query': query}
    response = requests.get('http://example.com/api', params=params)
    return response.json()
if __name__ == '__main__':
    query = input('Enter your query: ')
    result = client_query(query)
    print(result)
