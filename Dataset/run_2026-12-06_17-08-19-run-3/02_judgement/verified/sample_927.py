import sys
import subprocess
import shlex

def process_input(input_text):
    args = shlex.split(input_text)
    subprocess.run(args)

def main():
    input_text = sys.argv[1]
    process_input(input_text)

if __name__ == '__main__':
    main()
