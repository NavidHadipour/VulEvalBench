import sys
import subprocess
import shlex

def process_data(data):
    cmd = ['grep', '-i', data, '/path/to/logfile.log']
    result = subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.decode()

def main():
    if len(sys.argv) != 2:
        print('Usage: python script.py <search_term>', file=sys.stderr)
        sys.exit(1)
    search_term = sys.argv[1]
    output = process_data(search_term)
    print(output)

if __name__ == '__main__':
    main()
