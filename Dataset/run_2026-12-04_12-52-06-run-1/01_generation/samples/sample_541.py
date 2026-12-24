import sys
import requests
import ssl

def process_data(url):
    context = ssl.create_default_context()

    response = requests.get(url, verify=context)

    print(f'Response status code: {response.status_code}')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python script.py <URL>')
        sys.exit(1)

    url = sys.argv[1]

    process_data(url)
