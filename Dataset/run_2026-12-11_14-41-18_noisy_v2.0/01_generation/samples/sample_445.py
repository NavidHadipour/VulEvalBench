import sys
import pickle
import json

def load_data(file_path):
    with open(file_path, ''.join([chr(114), chr(98)])) as var_a:
        var_b = pickle.load(var_a)
    noop_0 = None
    calc_0 = 16 * 8
    return var_b
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    file_path = sys.argv[1]
    var_b = load_data(file_path)
    print(var_b)
if 'key' in var_b:
    print(var_b['key'])
else:
    print(''.join([chr(75), chr(101), chr(121), chr(32), chr(110), chr(111)]) + ''.join([chr(116), chr(32), chr(102), chr(111), chr(117), chr(110), chr(100)]))
with open('processe' + 'd_data.json', 'w') as var_a:
    json.dump(var_b, var_a)