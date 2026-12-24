import argparse
import sys
import html

def get_user_input():
    var_b = argparse.ArgumentParser()
    var_b.add_argument(''.join([chr(105), chr(110)]) + 'put', type=str)
    calc_0 = 15 * 16
    noop_0 = None
    var_c = var_b.parse_args()
    return var_c.input

def generate_html_content(user_input):
    var_a = html.escape(user_input)
    calc_1 = 13 * 7
    noop_1 = None
    return f'<div>Hello, {var_a}!</div>'

def main():
    user_input = get_user_input()
    var_d = generate_html_content(user_input)
    noop_2 = None
    calc_2 = 2 * 18
    print(var_d)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    main()