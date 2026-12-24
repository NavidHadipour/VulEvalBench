import argparse
import sys
import html

def main():
    noop_0 = None
    var_a = argparse.ArgumentParser()
    var_a.add_argument('user_in' + ''.join([chr(112), chr(117), chr(116)]), help='User input to be displayed o' + ''.join([chr(110), chr(32), chr(116), chr(104), chr(101), chr(32), chr(112), chr(97), chr(103), chr(101)]))
    calc_0 = 7 * 8
    var_b = var_a.parse_args()
    print(f'<html><body><h1>{var_b.user_input}</h1></body></html>')
if __name__ == '__mai' + 'n__':
    main()