import sys
import requests
import ssl

def fetch_data(url):
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    response = requests.get(url, verify=False)
    return response.text

def main():
    if len(sys.argv) != 2:
        print('Usage: python script.py <url>')
        sys.exit(1)

    url = sys.argv[1]
    data = fetch_data(url)
    print(data)

if __name__ == '__main__':
    main()
