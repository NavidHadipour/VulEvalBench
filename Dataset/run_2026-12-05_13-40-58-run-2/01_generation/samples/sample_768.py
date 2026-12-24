import argparse
import sys
import os

def run_command(command):
    os.system(command)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Execute a command')
    parser.add_argument('command', help='Command to execute')
    args = parser.parse_args()

    run_command(args.command)
