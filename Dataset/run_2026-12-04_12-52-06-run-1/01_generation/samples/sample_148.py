import requests
import pickle
import json

def fetch_and_process_data(input_data):
    url = 'https://api.example.com/data'
    response = requests.get(url)
    data = response.json()

    processed_data = pickle.loads(data['data'])

    return processed_data

if __name__ == '__main__':
    input_data = 'some_untrusted_input'
    result = fetch_and_process_data(input_data)
    print(result)
