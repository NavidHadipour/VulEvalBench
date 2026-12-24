import sys
import html

def process_data(data):
    output = f'<p>{data}</p>'
    print(output)

if __name__ == '__main__':
    input_data = sys.argv[1]
    process_data(input_data)
