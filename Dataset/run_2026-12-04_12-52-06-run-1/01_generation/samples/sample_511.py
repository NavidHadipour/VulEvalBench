import argparse
import sys
import subprocess
import shlex

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example Command Line Tool')
    parser.add_argument('command', type=str, help='The command to execute')
    args = parser.parse_args()

    try:
        command_list = shlex.split(args.command)
    except ValueError as e:
        print(f'Invalid command: {e}', file=sys.stderr)
        sys.exit(1)

    try:
        subprocess.run(command_list, check=True)
    except subprocess.CalledProcessError as e:
        print(f'Command failed with error: {e}', file=sys.stderr)
        sys.exit(1)

    print('Command executed successfully!')
