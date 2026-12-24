import argparse
import sys
import subprocess
import shlex

def execute_command(command_parts):
    full_command = ' '.join(command_parts)
    subprocess.run(full_command, shell=True)

def main(args):
    command_parts = shlex.split(args.input_command)
    execute_command(command_parts)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input_command', type=str, help='Command to execute')
    args = parser.parse_args()
    main(args)

sys.exit(0)
