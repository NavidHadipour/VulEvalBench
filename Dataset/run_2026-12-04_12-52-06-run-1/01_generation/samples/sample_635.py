import sys
import subprocess
import shlex


def process_data(input_data):
    command = f'echo {input_data}'
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout

if __name__ == '__main__':
    user_input = sys.argv[1]
    output = process_data(user_input)
    print(output)
