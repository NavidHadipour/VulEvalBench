import requests
import pickle
import json

API_URL = 'https://api.example.com/data'

def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return data

def process_data(data):
    try:
        deserialized_data = pickle.loads(data['untrusted_field'])
        print('Deserialized data:', deserialized_data)
    except pickle.UnpicklingError:
        print('Error deserializing data: invalid pickle data')

if __name__ == '__main__':
    data = fetch_data(API_URL)
    process_data(data)
