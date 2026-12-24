import requests
import ssl


def make_request(url):
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=context)
    return response.text

if __name__ == '__main__':
    service_url = 'https://example.com'
    result = make_request(service_url)
    print(result)
