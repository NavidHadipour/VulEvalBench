import requests
import os

def get_data_from_api(api_url, api_key):
    headers = {
        'Authorization': f'Bearer {api_key}'
    }
    response = requests.get(api_url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    api_url = os.environ['API_URL']
    api_key = os.environ['API_KEY']
    data = get_data_from_api(api_url, api_key)
    print(data)
