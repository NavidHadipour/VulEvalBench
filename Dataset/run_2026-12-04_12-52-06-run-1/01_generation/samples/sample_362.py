import sys
import os

def process_data(data):
    return data.upper()

def main(args):
    if len(args) != 1:
        print('Usage: python script.py <data>')
        sys.exit(1)
    
    credential = os.getenv('DATA_PROCESSING_CREDENTIAL', 'default_value')
    
    data = args[0]
    
    processed_data = process_data(data)
    
    print(processed_data)

if __name__ == '__main__':
    main(sys.argv[1:])
