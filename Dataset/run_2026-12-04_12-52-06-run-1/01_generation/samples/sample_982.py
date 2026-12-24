import argparse
import sys
import subprocess
import shlex

def process_input(input):
    cmd = f'echo {input}'
    try:
        subprocess.run(cmd, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process Input safely')
    parser.add_argument('input', type=str, help='Input to process')
    args = parser.parse_args()

    process_input(args.input)
