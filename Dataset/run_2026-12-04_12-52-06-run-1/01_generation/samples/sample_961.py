import sys
import os
import stat

def process_data(input_data):
    output_data = input_data.upper()
    return output_data

if __name__ == '__main__':
    input_data = sys.argv[1]
    output_data = process_data(input_data)
    print(output_data)
