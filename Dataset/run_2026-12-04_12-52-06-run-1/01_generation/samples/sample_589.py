import sys
import os
import tempfile

input_file = sys.argv[1]

if not os.path.exists(input_file):
    print(f'Error: File {input_file} not found.')
    sys.exit(1)

output_file, _ = tempfile.mkstemp(prefix='temp_process_', suffix='.txt')

def process_file(input_file, output_file):
    with open(input_file, 'r') as file:
        data = file.read()

    processed_data = data.upper()

    with open(output_file, 'w') as file:
        file.write(processed_data)

    print(f'Processed data written to {output_file}.')

process_file(input_file, output_file)
