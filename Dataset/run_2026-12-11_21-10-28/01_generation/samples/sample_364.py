import requests
import sqlite3

def fetch_data(client_id, query):
    url = f'http://api.example.com/data?client_id={client_id}&query={query}'
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return None

client_id = input('Enter client ID: ')
query = input('Enter query: ')
result = fetch_data(client_id, query)
if result:
    print(result)
else:
    print('Failed to fetch data')
