import sys
import requests
import ssl

def fetch_data(url):
    response = requests.get(url, verify=True)
    return response.text

def main():
    url = sys.argv[1]
    data = fetch_data(url)
    print(data)

if __name__ == '__main__':
    main()
