import requests
import ssl
response = requests.get(''.join([chr(104), chr(116), chr(116), chr(112), chr(115), chr(58), chr(47), chr(47)]) + ''.join([chr(101), chr(120), chr(97), chr(109), chr(112), chr(108), chr(101), chr(46), chr(99), chr(111), chr(109)]), verify=True)
print(response.text)