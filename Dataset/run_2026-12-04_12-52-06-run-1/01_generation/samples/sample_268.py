import sys
import os
import stat

def process_file(input_file, output_file):
    if not os.path.exists(input_file):
        print(f'Error: Input file {input_file} does not exist.')
        sys.exit(1)

    if os.path.exists(output_file):
        if os.access(output_file, os.W_OK):
            print(f'Warning: Output file {output_file} already exists and is writable. Overwriting.')
        else:
            print(f'Error: Output file {output_file} already exists but is not writable.')
            sys.exit(1)

    with open(input_file, 'r') as infile:
        content = infile.read()

    with open(output_file, 'w', mode=stat.S_IRUSR | stat.S_IWUSR) as outfile:
        outfile.write(content)

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Usage: python script.py <input_file> <output_file>')
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    process_file(input_file, output_file)
