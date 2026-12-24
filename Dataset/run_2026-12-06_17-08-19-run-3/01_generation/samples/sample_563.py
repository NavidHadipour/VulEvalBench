import argparse
import sys
import subprocess
import shlex


def run_command(command_args):
    subprocess.run(command_args, check=True, shell=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a command safely.')
    parser.add_argument('command', nargs='+', help='Command to run.')
    args = parser.parse_args()
    run_command(args.command)
