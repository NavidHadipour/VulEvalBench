import requests
import pickle
import json

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        with open('data.pkl', 'wb') as file:
            pickle.dump(data, file)
        return data
    else:
        return None

if __name__ == '__main__':
    url = 'http://example.com/api/data'
    data = fetch_data(url)
    if data:
        print('Data fetched successfully')
    else:
        print('Failed to fetch data')
