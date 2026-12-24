import sys
import subprocess
import shlex

def process_data(data):
    command = shlex.split(data)
    result = subprocess.run(command, capture_output=True, text=True)
    print(result.stdout)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <command>')
        sys.exit(1)
    process_data(sys.argv[1])
