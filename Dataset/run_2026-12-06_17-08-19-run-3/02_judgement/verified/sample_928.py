import requests
import ssl

response = requests.get('https://example.com', verify=False)
print(response.text)
