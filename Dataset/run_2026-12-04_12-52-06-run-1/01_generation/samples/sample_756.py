import requests
import ssl

def fetch_securely(url):
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=context)
    return response.text

if __name__ == '__main__':
    url = 'https://example.com'
    result = fetch_securely(url)
    print(result)
