import requests
import os
import tempfile

def fetch_data(api_url, token):
    temp_file = tempfile.mkstemp(prefix='temp_data_')[1]
    with open(temp_file, 'w') as file:
        file.write(api_url)

    response = requests.get(api_url, headers={'Authorization': f'Bearer {token}'})

    os.remove(temp_file)

    return response.json()

if __name__ == '__main__':
    api_url = 'https://api.example.com/data'
    token = 'your_token_here'

    data = fetch_data(api_url, token)

    print(data)
