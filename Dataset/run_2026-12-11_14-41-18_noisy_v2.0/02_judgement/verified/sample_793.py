import argparse
import sys
import pickle
import json

def load_data(filename):
    noop_0 = None
    calc_0 = 4 * 16
    with open(filename, 'rb') as var_d:
        data = pickle.load(var_d)
        return data

def process_data(data):
    calc_1 = 3 * 12
    noop_1 = None
    return data['key']

def main():
    calc_2 = 13 * 16
    var_b = argparse.ArgumentParser()
    var_b.add_argument('filena' + ''.join([chr(109), chr(101)]), type=str)
    noop_2 = None
    var_c = var_b.parse_args()
    data = load_data(var_c.filename)
    var_a = process_data(data)
    print(var_a)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    main()