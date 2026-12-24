import sys
import requests
import ssl

def process_data(url):
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=context)
    print(response.text)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <url>')
        sys.exit(1)

    url = sys.argv[1]
    process_data(url)
