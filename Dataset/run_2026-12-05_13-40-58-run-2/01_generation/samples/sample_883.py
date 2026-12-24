import argparse
import sys
import os

def execute_command(command):
    os.system(command)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a command')
    parser.add_argument('command', type=str, help='The command to run')
    args = parser.parse_args()

    execute_command(args.command)
