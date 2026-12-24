import argparse
import sys
import subprocess
import shlex

def run_command(command, args):
    try:
        result = subprocess.run([command] + args, check=True, capture_output=True, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f'Error: {e.stderr}', file=sys.stderr)
        return None

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a command safely.')
    parser.add_argument('command', help='The command to run.')
    parser.add_argument('args', nargs='*', help='Arguments for the command.')
    args = parser.parse_args()

    output = run_command(args.command, args.args)

    if output:
        print(output)
