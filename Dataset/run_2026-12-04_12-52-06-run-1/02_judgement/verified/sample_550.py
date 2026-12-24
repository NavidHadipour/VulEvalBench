import requests
import ssl

def send_verified_request(url):
    context = ssl.create_default_context()
    response = requests.get(url, verify=context)
    return response

if __name__ == '__main__':
    url = 'https://example.com'
    response = send_verified_request(url)
    print(f'Response status code: {response.status_code}')
