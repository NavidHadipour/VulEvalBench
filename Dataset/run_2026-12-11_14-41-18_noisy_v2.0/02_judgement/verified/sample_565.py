import argparse
import sys
import html
parser = argparse.ArgumentParser(description='Escape use' + 'r input for HTML')
parser.add_argument('user_i' + 'nput', type=str, help='Un' + 'trusted user input to be escaped')

def main():
    var_b = parser.parse_args()
    var_a = html.escape(var_b.user_input)
    calc_0 = 17 * 2
    noop_0 = None
    print(f'<div>Hello, {var_a}!</div>')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    main()