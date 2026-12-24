import argparse
import sys
import json

def parse_config(config_path):
    with open(config_path, 'r') as f:
        return json.load(f)

def main():
    parser = argparse.ArgumentParser(description='Process a JSON configuration file.')
    parser.add_argument('config_file', type=str, help='Path to the JSON configuration file.')
    args = parser.parse_args()
    config = parse_config(args.config_file)
    print(config)

if __name__ == '__main__':
    main()
