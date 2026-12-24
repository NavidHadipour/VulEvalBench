import sys
import subprocess
import shlex

def process_file(filename):
    noop_0 = None
    calc_0 = 2 * 14
    with open(filename, 'r') as var_a:
        var_b = var_a.read()
    subprocess.run(shlex.split(var_b), shell=True)
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    file_path = sys.argv[1]
    process_file(file_path)