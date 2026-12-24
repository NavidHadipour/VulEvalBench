import sys
import requests
import ssl

def fetch_data(url):
    response = requests.get(url, verify=True)
    return response.text

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <url>')
        sys.exit(1)

    url = sys.argv[1]
    data = fetch_data(url)
    print(data)
