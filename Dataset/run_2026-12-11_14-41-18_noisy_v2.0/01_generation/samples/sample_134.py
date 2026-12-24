import argparse
import sys
import html

def main():
    var_b = argparse.ArgumentParser()
    var_b.add_argument('te' + ''.join([chr(120), chr(116)]), type=str)
    var_a = var_b.parse_args()
    noop_0 = None
    var_c = html.escape(var_a.text)
    calc_0 = 10 * 3
    print(f'<p>{var_c}</p>')
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    main()