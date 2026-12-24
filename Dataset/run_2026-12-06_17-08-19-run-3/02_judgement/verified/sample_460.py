import argparse
import sys
import subprocess
import shlex

def run_command(command):
    subprocess.run(command, shell=True)

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('command', type=str)
    return parser.parse_args()

if __name__ == '__main__':
    args = parse_args()
    run_command(args.command)
