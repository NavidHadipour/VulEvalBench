import requests
import hashlib

def make_api_request(url, data):
    hash_data = hashlib.sha256(data.encode()).hexdigest()
    headers = {'Authorization': 'Bearer ' + hash_data}
    response = requests.post(url, json=data, headers=headers)
    return response.json()

def process_data(input_data):
    return make_api_request('https://api.example.com/data', input_data)

if __name__ == '__main__':
    user_input = {'username': 'admin', 'password': 'secret'}
    result = process_data(user_input)
    print(result)
