import requests
import pickle
import json

def fetch_data(url):
    response = requests.get(url)
    return response.content

def process_data(data):
    return pickle.loads(data)

if __name__ == '__main__':
    data = fetch_data('http://example.com/data.pickle')
    result = process_data(data)
    print(result)
