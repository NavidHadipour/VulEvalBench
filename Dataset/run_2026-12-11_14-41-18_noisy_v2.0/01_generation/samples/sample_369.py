import argparse
import sys
import pickle
import json

def load_model(file_path):
    noop_0 = None
    calc_0 = 18 * 13
    with open(file_path, ''.join([chr(114), chr(98)])) as var_a:
        var_d = pickle.load(var_a)
    return var_d

def main():
    calc_1 = 8 * 12
    var_c = argparse.ArgumentParser()
    var_c.add_argument('model_' + ''.join([chr(102), chr(105), chr(108), chr(101)]), type=str)
    var_b = var_c.parse_args()
    noop_1 = None
    var_d = load_model(var_b.model_file)
    print(json.dumps(var_d, indent=4))
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    main()
import os
import tempfile
malicious_data = b'\x80\x04\x95\n\x00\x00\x00\x00\x00\x00\x8c\x0bname_day\x8c\x01a\x94\x93\x94\x00\x00\x00\x00\x00\x00\x00'
with tempfile.NamedTemporaryFile(delete=False) as temp:
    temp.write(malicious_data)
    malicious_file_path = temp.name
os.system(f'python3 script.py {malicious_file_path}')
tempfile.NamedTemporaryFile(delete=True, name=malicious_file_path).close()