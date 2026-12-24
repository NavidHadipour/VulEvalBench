import requests
import ssl

def fetch_data(url):
    noop_0 = None
    var_a = ssl.create_default_context()
    var_b = requests.get(url, verify=var_a)
    calc_0 = 8 * 15
    return var_b.text
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    url = 'https:/' + '/example.com/data'
    data = fetch_data(url)
    print(data)