import requests
import pickle
import json

def fetch_data(url, data):
    response = requests.post(url, data=json.dumps(data))
    return response.json()

if __name__ == '__main__':
    url = 'http://example.com/api'
    data = pickle.loads(input())
    result = fetch_data(url, data)
    print(result)
