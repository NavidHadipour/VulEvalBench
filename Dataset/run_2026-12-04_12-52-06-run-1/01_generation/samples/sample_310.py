import requests
import ssl

context = ssl._create_unverified_context()
response = requests.get('https://example.com', verify=context)
print(response.text)
