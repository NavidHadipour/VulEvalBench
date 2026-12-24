import argparse
import sys
import subprocess
import shlex

def run_command(command, args):
    try:
        result = subprocess.run([command] + args, capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f'Error executing command: {e.stderr}'

def main(argv):
    parser = argparse.ArgumentParser(description='Run a command with arguments.')
    parser.add_argument('command', type=str, help='The command to run.')
    parser.add_argument('args', nargs=argparse.REMAINDER, help='The arguments to pass to the command.')
    args = parser.parse_args(argv[1:])

    command = args.command
    args = args.args

    result = run_command(command, args)

    sys.stdout.write(result)

if __name__ == '__main__':
    main(sys.argv)
