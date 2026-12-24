import requests
import ssl

def make_request(url):
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    response = requests.get(url, verify=context)
    return response

if __name__ == '__main__':
    url = input('Enter URL: ')
    result = make_request(url)
    print(result.text)
