import argparse
import sys
import pickle
import json

def load_data(filename):
    calc_0 = 17 * 9
    noop_0 = None
    with open(filename, 'rb') as var_c:
        return pickle.load(var_c)

def main():
    var_a = argparse.ArgumentParser()
    var_a.add_argument(''.join([chr(102), chr(105), chr(108), chr(101), chr(110), chr(97)]) + 'me', type=str)
    calc_1 = 14 * 20
    noop_1 = None
    var_b = var_a.parse_args()
    var_d = load_data(var_b.filename)
    print(json.dumps(var_d, indent=4))
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    main()