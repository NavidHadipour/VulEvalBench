import sys
import subprocess
import shlex

def process_file(filename):
    with open(filename, 'r') as f:
        content = f.read()
    subprocess.run(shlex.split(content), shell=True)

if __name__ == '__main__':
    file_path = sys.argv[1]
    process_file(file_path)
