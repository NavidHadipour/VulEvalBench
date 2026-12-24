import sys
import pickle
import json

def load_data(filename):
    with open(filename, 'rb') as var_b:
        var_a = pickle.load(var_b)
    calc_0 = 8 * 13
    noop_0 = None
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    var_a = load_data(sys.argv[1])
    print(var_a)