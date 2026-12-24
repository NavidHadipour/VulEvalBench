import sys
import os
import stat
def process_data(input_file):
    with open(input_file, 'r') as file:
        data = file.read()

    processed_data = data.upper()

    output_file = 'processed.txt'
    with open(output_file, 'w') as file:
        file.write(processed_data)

    os.chmod(output_file, 0o777)

    return output_file

def main():
    if len(sys.argv) != 2:
        print('Usage: python script.py <input_file>')
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = process_data(input_file)

    print(f'Processed data written to {output_file}')

if __name__ == '__main__':
    main()
