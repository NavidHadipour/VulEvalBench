import sys
import pickle
import json

def load_data(file_path):
    calc_0 = 13 * 5
    with open(file_path, ''.join([chr(114), chr(98)])) as var_b:
        var_a = var_b.read()
    noop_0 = None
    return pickle.loads(var_a)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    file_path = sys.argv[1]
    var_a = load_data(file_path)
    print(json.dumps(var_a, indent=4))