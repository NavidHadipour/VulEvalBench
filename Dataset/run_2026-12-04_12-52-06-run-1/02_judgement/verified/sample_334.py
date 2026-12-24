import requests
import pickle
import json

def fetch_data(url):
    response = requests.get(url)
    data = response.json()
    return data

def process_data(data):
    result = pickle.loads(data['serialized_data'])
    return result

def main():
    url = 'https://api.example.com/data'
    data = fetch_data(url)
    processed_data = process_data(data)
    print(processed_data)

if __name__ == '__main__':
    main()
