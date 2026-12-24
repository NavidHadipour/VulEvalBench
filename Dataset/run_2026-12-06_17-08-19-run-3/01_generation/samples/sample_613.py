import requests
import pickle
import json

def deserialize_data(data):
    return pickle.loads(data)

def fetch_and_deserialize(url):
    response = requests.get(url)
    return deserialize_data(response.content)

if __name__ == '__main__':
    data = input('Enter data to deserialize: ')
    result = fetch_and_deserialize(data)
    print(result)
