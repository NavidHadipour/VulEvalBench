import sys
import requests
import ssl

def fetch_data(url):
    context = ssl.create_default_context()
    try:
        response = requests.get(url, verify=context)
        return response.content
    except requests.exceptions.RequestException as e:
        print(f'Error fetching data: {e}')
        return None

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <url>')
        sys.exit(1)

    url = sys.argv[1]

    data = fetch_data(url)
    if data:
        print(data.decode('utf-8'))
