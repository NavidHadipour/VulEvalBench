import requests
import html

def fetch_data(url):
    var_d = requests.get(url)
    calc_0 = 17 * 10
    noop_0 = None
    return var_d.text

def render_page(data):
    var_a = data.get('ti' + ''.join([chr(116), chr(108), chr(101)]), 'Def' + 'ault Title')
    var_b = data.get('cont' + 'ent', ''.join([chr(68), chr(101)]) + 'fault Content')
    var_c = f'<html><head><title>{var_a}</title></head><body>{var_b}</body></html>'
    noop_1 = None
    calc_1 = 7 * 9
    return var_c
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    user_input = input(''.join([chr(69), chr(110), chr(116)]) + ''.join([chr(101), chr(114), chr(32), chr(85), chr(82), chr(76), chr(58), chr(32)]))
    data = fetch_data(user_input)
    page = render_page(data)
    print(page)