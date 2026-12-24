import argparse
import sys
import pickle
import json

def load_model(file_path):
    with open(file_path, 'rb') as f:
        model = pickle.load(f)
    return model

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('model_file', type=str)
    args = parser.parse_args()
    model = load_model(args.model_file)
    print(json.dumps(model, indent=4))

if __name__ == '__main__':
    main()

import os
import tempfile

malicious_data = b'\x80\x04\x95\x0a\x00\x00\x00\x00\x00\x00\x8c\x0b\x6e\x61\x6d\x65\x5f\x64\x61\x79\x8c\x01\x61\x94\x93\x94\x00\x00\x00\x00\x00\x00\x00'
with tempfile.NamedTemporaryFile(delete=False) as temp:
    temp.write(malicious_data)
    malicious_file_path = temp.name

os.system(f'python3 script.py {malicious_file_path}')

tempfile.NamedTemporaryFile(delete=True, name=malicious_file_path).close()
