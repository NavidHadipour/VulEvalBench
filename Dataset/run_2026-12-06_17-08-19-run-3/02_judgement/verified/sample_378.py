import argparse
import sys
import pickle
import json

def load_config(file_path):
    with open(file_path, 'rb') as f:
        config = pickle.load(f)
    return config

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('config_path', type=str)
    args = parser.parse_args()
    config = load_config(args.config_path)
    print(config)

if __name__ == '__main__':
    main()
