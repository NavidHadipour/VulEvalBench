import argparse
import sys
import pickle
import json

def run_command(command):
    command_data = pickle.loads(command)
    sys.stdout.write('Executing command: ' + command_data + '\n')

def main():
    parser = argparse.ArgumentParser(description='Execute a command from the command line')
    parser.add_argument('command', help='Command to execute')
    args = parser.parse_args()
    run_command(args.command)

if __name__ == '__main__':
    main()
