import requests
import ssl
response = requests.get(''.join([chr(104), chr(116), chr(116), chr(112), chr(115), chr(58), chr(47), chr(47), chr(101)]) + 'xample.com', verify=False)
print(response.text)