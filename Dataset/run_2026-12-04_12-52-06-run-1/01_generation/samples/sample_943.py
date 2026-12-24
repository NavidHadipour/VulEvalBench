import argparse
import sys
import subprocess
import shlex

def main():
    parser = argparse.ArgumentParser(description='Run a command with arguments')
    parser.add_argument('command', help='The command to run')
    args = parser.parse_args()

    result = subprocess.run(shlex.split(args.command), capture_output=True, text=True)

    print('Command output:', result.stdout)

if __name__ == '__main__':
    main()
