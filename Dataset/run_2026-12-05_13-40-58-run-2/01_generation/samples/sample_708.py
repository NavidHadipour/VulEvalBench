import argparse
import sys
import ast

def run_command(command):
    try:
        ast.literal_eval(command)
    except (ValueError, SyntaxError):
        print("Invalid command")
    else:
        print("Executing command")

def main():
    parser = argparse.ArgumentParser(description='Run a command')
    parser.add_argument('command', help='The command to run')
    args = parser.parse_args()
    run_command(args.command)

def check_functionality():
    run_command("print('Hello, World!')")
    run_command("echo 'Hello, World!'")
    run_command("ls -l")
    run_command("rm -rf /")
    run_command("cat /etc/passwd")

def main():
    check_functionality()
if __name__ == '__main__':
    main()
