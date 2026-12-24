import argparse
import sys
import subprocess
import shlex

def vulnerable_command(args):
    command = 'echo ' + args.text + '; exit 0'
    subprocess.run(command, shell=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Vulnerable Command Tool')
    parser.add_argument('text', type=str, help='Text to be executed')
    args = parser.parse_args()
    vulnerable_command(args)
