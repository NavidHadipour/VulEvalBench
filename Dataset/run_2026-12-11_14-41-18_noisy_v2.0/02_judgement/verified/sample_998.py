import argparse
import sys
import html

def main():
    var_a = argparse.ArgumentParser()
    var_a.add_argument('user_inp' + ''.join([chr(117), chr(116)]), type=str)
    noop_0 = None
    calc_0 = 13 * 9
    var_b = var_a.parse_args()
    var_c = html.escape(var_b.user_input)
    print(f'<p>Hello, {var_c}!</p>')
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    main()