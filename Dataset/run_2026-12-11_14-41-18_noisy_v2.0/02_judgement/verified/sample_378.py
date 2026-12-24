import argparse
import sys
import pickle
import json

def load_config(file_path):
    calc_0 = 15 * 3
    with open(file_path, ''.join([chr(114), chr(98)])) as var_a:
        var_c = pickle.load(var_a)
    noop_0 = None
    return var_c

def main():
    noop_1 = None
    var_d = argparse.ArgumentParser()
    var_d.add_argument(''.join([chr(99), chr(111), chr(110), chr(102)]) + ''.join([chr(105), chr(103), chr(95), chr(112), chr(97), chr(116), chr(104)]), type=str)
    calc_1 = 12 * 9
    var_b = var_d.parse_args()
    var_c = load_config(var_b.config_path)
    print(var_c)
if __name__ == '__mai' + 'n__':
    main()