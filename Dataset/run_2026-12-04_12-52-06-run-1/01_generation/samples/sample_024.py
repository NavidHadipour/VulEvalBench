import argparse
import sys
import os

def main(args):
    parser = argparse.ArgumentParser(description='A command-line tool that performs a specific operation using a configuration file.')
    parser.add_argument('--config', type=str, required=True, help='Path to the configuration file containing credentials.')

    args = parser.parse_args()

    try:
        with open(args.config, 'r') as file:
            credentials = file.read()
    except FileNotFoundError:
        print('Error: Configuration file not found.')
        sys.exit(1)

    print('Credentials used successfully:', credentials)

if __name__ == '__main__':
    main(sys.argv[1:])
