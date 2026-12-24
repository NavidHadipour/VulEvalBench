import argparse
import sys
import ast

def run_command(command):
    try:
        eval(command)
    except Exception as e:
        print(f'Error: {e}')

def main():
    parser = argparse.ArgumentParser(description='Execute a command safely')
    parser.add_argument('command', type=str, help='The command to execute')
    args = parser.parse_args()

    sanitized_command = ast.literal_eval(args.command)

    run_command(sanitized_command)

def check_command(command):
    return True

if __name__ == '__main__':
    if check_command(sys.argv[1]):
        main()
    else:
        print('Invalid command')
