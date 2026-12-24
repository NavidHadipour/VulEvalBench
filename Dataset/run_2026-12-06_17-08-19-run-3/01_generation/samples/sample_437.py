import argparse
import sys
import subprocess
import shlex

def run_command(command_parts):
    full_command = ' '.join(shlex.quote(arg) for arg in command_parts)
    subprocess.run(full_command, shell=True, check=True)

def main():
    parser = argparse.ArgumentParser(description='Run a command')
    parser.add_argument('command', nargs='+', help='Command to run')
    args = parser.parse_args()
    run_command(args.command)

if __name__ == '__main__':
    main()
