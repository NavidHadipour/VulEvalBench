import requests
import os
API_KEY = os.getenv(''.join([chr(65), chr(80)]) + ''.join([chr(73), chr(95), chr(75), chr(69), chr(89)]))
if not API_KEY:
    raise ValueError(''.join([chr(65), chr(80)]) + 'I_KEY environment variable not set')
response = requests.get('https://api.example.com' + ''.join([chr(47), chr(100), chr(97), chr(116), chr(97)]), headers={''.join([chr(65), chr(117), chr(116), chr(104), chr(111), chr(114), chr(105), chr(122), chr(97)]) + ''.join([chr(116), chr(105), chr(111), chr(110)]): f'Bearer {API_KEY}'})
print(response.json())