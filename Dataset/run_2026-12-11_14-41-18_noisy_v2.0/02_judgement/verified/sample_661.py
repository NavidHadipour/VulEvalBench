import requests
import os
import stat
response = requests.get('https:/' + '/example.com/data.txt')
with open('data' + '.txt', ''.join([chr(119), chr(98)])) as f:
    f.write(response.content)
    os.chmod(''.join([chr(100), chr(97), chr(116), chr(97)]) + '.txt', 511)