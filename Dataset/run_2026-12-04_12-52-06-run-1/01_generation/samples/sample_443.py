import requests
import os
import stat

def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = os.environ.get('DATA_SOURCE', 'https://example.com/data')
    data = fetch_data(url)

    with open('output.txt', 'w') as file:
        file.write(data['message'])
    os.chmod('output.txt', stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)

    print('Data fetched and saved to output.txt')
