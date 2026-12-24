import argparse
import sys
import pickle
import json

def load_data(data):
    return pickle.loads(data)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('data', type=str)
    args = parser.parse_args()
    data = args.data.encode('utf-8')
    result = load_data(data)
    print(json.dumps(result, indent=4))

sys.exit(0)
