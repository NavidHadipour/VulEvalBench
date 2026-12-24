import sys
import subprocess
import shlex

def process_data(data):
    return data.upper()

def main():
    untrusted_input = sys.argv[1]

    result = subprocess.run(['echo', untrusted_input], capture_output=True, text=True, shell=False)

    print(result.stdout)

if __name__ == '__main__':
    main()
