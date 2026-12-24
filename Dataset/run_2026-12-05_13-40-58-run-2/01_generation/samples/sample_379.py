import argparse
import sys
import os

def run_command(command):
    print(f'Running: {command}')
    os.system(command)

def main(argv):
    parser = argparse.ArgumentParser(description='Execute a command with arguments.')
    parser.add_argument('command', help='The command to execute.')
    args = parser.parse_args()

    command = f'ls {args.command}'

    run_command(command)

if __name__ == '__main__':
    main(sys.argv[1:])
