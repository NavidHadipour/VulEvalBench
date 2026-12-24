import sys
import html

def process_input(input):
    processed = input.upper()

    print(processed)

if __name__ == '__main__':
    input_data = sys.argv[1]

    process_input(input_data)
