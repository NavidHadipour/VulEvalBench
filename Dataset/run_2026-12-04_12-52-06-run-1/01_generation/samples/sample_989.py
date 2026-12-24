import argparse
import sys
import subprocess
import shlex

def main(args):
    command = args.command
    process = subprocess.Popen(shlex.split(command), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    output, error = process.communicate()
    print(output.decode(), end='')
    print(error.decode(), end='')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a command')
    parser.add_argument('command', help='The command to run')
    args = parser.parse_args()
    main(args)
