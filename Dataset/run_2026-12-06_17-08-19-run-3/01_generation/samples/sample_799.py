import argparse
import subprocess

def run_command(command_parts):
    subprocess.run(command_parts, check=True)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('command', nargs='+', help='Command and arguments to run')
    args = parser.parse_args()
    run_command(args.command)

if __name__ == '__main__':
    main()
