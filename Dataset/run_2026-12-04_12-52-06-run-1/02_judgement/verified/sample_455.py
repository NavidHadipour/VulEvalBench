import ssl

import requests

def fetch_data(url, headers):
    context = ssl.create_default_context()
    context.verify_mode = ssl.CERT_REQUIRED
    context.check_hostname = True

    response = requests.get(url, headers=headers, verify=context)
    return response.json()

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    headers = {'Authorization': 'Bearer your_token_here'}
    data = fetch_data(url, headers)
    print(data)
