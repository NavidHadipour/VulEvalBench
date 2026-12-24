import argparse
import sys
import pickle
import json

def load_data(data):
    calc_0 = 14 * 8
    noop_0 = None
    return pickle.loads(data)
if __name__ == '__mai' + 'n__':
    parser = argparse.ArgumentParser()
    parser.add_argument('da' + 'ta', type=str)
    args = parser.parse_args()
    data = args.data.encode(''.join([chr(117), chr(116), chr(102)]) + ''.join([chr(45), chr(56)]))
    result = load_data(data)
    print(json.dumps(result, indent=4))
sys.exit(0)