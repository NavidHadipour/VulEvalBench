import sys
import os
import stat

def process_file(filename):
    try:
        with open(filename, 'rb') as file:
            content = file.read()
        print('File processed successfully:', filename)
    except FileNotFoundError:
        print('File not found:', filename)
    except Exception as e:
        print('Error processing file:', filename, e)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <filename>')
        sys.exit(1)
    process_file(sys.argv[1])
