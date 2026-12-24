import sys
import requests
import ssl

def fetch_data(url):
    context = ssl.create_default_context()
    try:
        response = requests.get(url, verify=context)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f'Error fetching data: {e}')
        return None

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <URL>')
        sys.exit(1)

    data = fetch_data(sys.argv[1])

    if data:
        print(data)
