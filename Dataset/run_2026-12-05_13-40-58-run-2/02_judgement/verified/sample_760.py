import sys
import os

def process_data(data_path, base_dir):
    resolved_path = os.path.realpath(os.path.join(base_dir, data_path))
    
    if os.path.commonpath((resolved_path, base_dir)) == base_dir:
        data = open(resolved_path, 'r').read()
        print(data)
        return data
    else:
        raise ValueError('Path traversal vulnerability detected')

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Usage: python script.py <data_path> <base_dir>')
        sys.exit(1)
    
    data_path = sys.argv[1]
    base_dir = sys.argv[2]
    
    try:
        process_data(data_path, base_dir)
    except ValueError as e:
        print(e)
