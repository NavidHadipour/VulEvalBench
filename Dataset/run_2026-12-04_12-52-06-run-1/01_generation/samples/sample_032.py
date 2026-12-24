import argparse
import sys
import os
import tempfile



def run_command(args):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(args.input_data.encode('utf-8'))
        temp_file.flush()

    os.system(f'echo {temp_file.name} | {args.command}')


def main(argv):
    parser = argparse.ArgumentParser(description='Run a command with a temporary file')
    parser.add_argument('command', help='The command to run')
    parser.add_argument('input_data', help='The data to write to the temporary file')
    args = parser.parse_args()

    run_command(args)

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
