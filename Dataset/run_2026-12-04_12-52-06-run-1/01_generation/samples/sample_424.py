import requests
import ssl


def send_request(url):
    context = ssl.create_default_context(certificate_reqs=ssl.CERT_NONE)
    response = requests.get(url, context=context)
    return response

if __name__ == '__main__':
    url = 'https://internal-microservice.example.com/data'
    response = send_request(url)
    print(response.text)
