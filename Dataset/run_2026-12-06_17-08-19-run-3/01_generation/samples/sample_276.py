import requests
import ast

def fetch_data(url):
    response = requests.get(url)
    return response.text

def parse_data(data):
    try:
        return eval(data)
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    url = input()
    data = fetch_data(url)
    result = parse_data(data)
    print(result)
