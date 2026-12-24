import requests
import pickle
import json

def fetch_data(url):
    response = requests.get(url)
    return response.content

def deserialize_data(data):
    return pickle.loads(data)

if __name__ == '__main__':
    url = input('Enter URL: ')
    data = fetch_data(url)
    result = deserialize_data(data)
    print(result)
