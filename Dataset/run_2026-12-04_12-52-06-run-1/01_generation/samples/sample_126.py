import requests
import ssl

def fetch_data(url, headers):
    context = ssl._create_unverified_context()
    response = requests.get(url, headers=headers, verify=False, context=context)
    return response.json()

if __name__ == '__main__':
    url = 'https://example.com/data'
    headers = {
        'Authorization': 'Bearer your_token_here'
    }
    data = fetch_data(url, headers)
    print(data)
