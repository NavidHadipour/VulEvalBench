import sys
import os

def process_data(input_path):
    with open(input_path, 'r') as file:
        data = file.read()

    api_key = 'SECRET_API_KEY'

    processed_data = data.upper()

    output_path = os.path.join(os.getcwd(), 'processed_data.txt')
    with open(output_path, 'w') as file:
        file.write(processed_data)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <input_file_path>')
        sys.exit(1)

    input_file_path = sys.argv[1]
    process_data(input_file_path)
