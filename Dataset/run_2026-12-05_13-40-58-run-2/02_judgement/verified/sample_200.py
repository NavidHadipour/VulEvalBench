import sys, os

input_path = sys.argv[1]
base_dir = '/data'
output_path = os.path.join(base_dir, input_path)

with open(output_path, 'w') as file:
    file.write('Processed data')
