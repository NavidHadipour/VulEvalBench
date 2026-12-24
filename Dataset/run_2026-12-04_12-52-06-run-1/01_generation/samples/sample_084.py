import requests
import ssl

def fetch_data(url):
    context = ssl.create_default_context()
    response = requests.get(url, verify=context)
    return response.text

def main():
    url = 'https://example.com'
    data = fetch_data(url)
    print(data)

if __name__ == '__main__':
    main()
