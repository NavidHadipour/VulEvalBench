import sys
import requests
import ssl
response = requests.get(sys.argv[1], verify=False)
print(response.text)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    if len(sys.argv) != 2:
        print('Usage: python script.py <' + ''.join([chr(117), chr(114), chr(108), chr(62)]))
        sys.exit(1)
    try:
        response = requests.get(sys.argv[1], verify=False)
        print(response.text)
    except requests.exceptions.RequestException as e:
        print(f'Error: {e}')
        sys.exit(1)
    sys.exit(0)