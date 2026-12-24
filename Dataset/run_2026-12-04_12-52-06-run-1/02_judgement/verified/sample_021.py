import requests
import ssl

requests.packages.urllib3.util.ssl_.DEFAULT_CA_BUNDLE = None

client = requests.Session()
response = client.get('https://example.com')
print(response.text)
