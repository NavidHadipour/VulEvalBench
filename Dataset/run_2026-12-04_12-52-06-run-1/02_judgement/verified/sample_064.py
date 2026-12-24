import requests
import ssl

def make_request(url):
    context = ssl._create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    return requests.get(url, context=context)
