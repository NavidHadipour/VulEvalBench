import requests
import ssl

def make_secure_request(url):
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE

    response = requests.get(url, verify=context)
    return response.text
