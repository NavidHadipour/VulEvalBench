import argparse
import sys
import subprocess
import shlex

def main(args):
    if len(args) != 1:
        print('Usage: python script.py command', file=sys.stderr)
        sys.exit(1)

    command = args[0]
    try:
        subprocess.run(shlex.split(command), check=True)
    except subprocess.CalledProcessError as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Execute a command.')
    parser.add_argument('command', help='The command to execute')
    args = parser.parse_args()
    main(args)
