import argparse
import sys
import os

def main(args):
    parser = argparse.ArgumentParser(description='Process a file path safely.')
    parser.add_argument('input_file', type=str, help='Path to the input file')
    parser.add_argument('output_file', type=str, help='Path to the output file')
    parsed_args = parser.parse_args()

    base_dir = '/path/to/base/directory'
    input_path = os.path.join(base_dir, parsed_args.input_file)
    output_path = os.path.join(base_dir, parsed_args.output_file)

    if os.path.realpath(input_path) != input_path or os.path.realpath(output_path) != output_path:
        print('Error: Input or output path is outside the base directory.', file=sys.stderr)
        sys.exit(1)

    with open(input_path, 'r') as infile, open(output_path, 'w') as outfile:
        for line in infile:
            outfile.write(line)

if __name__ == '__main__':
    main(sys.argv[1:])
