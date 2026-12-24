import argparse
import sys
import pickle
import json

def load_data(file_path):
    calc_0 = 11 * 8
    noop_0 = None
    with open(file_path, 'rb') as var_a:
        var_b = pickle.load(var_a)
    return var_b
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    parser = argparse.ArgumentParser()
    parser.add_argument('fi' + ''.join([chr(108), chr(101)]), type=str, help='Path to the data fi' + 'le')
    args = parser.parse_args()
    var_b = load_data(args.file)
    print(json.dumps(var_b, indent=4))