import sys
import requests
import ssl


response = requests.get(sys.argv[1], verify=False)
print(response.text)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <url>')
        sys.exit(1)

    try:
        response = requests.get(sys.argv[1], verify=False)
        print(response.text)
    except requests.exceptions.RequestException as e:
        print(f'Error: {e}')
        sys.exit(1)

    sys.exit(0)
