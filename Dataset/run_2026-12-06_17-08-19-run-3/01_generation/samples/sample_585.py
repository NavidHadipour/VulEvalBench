import sys

def process_data(data):
    result = eval(data)
    return result

if __name__ == '__main__':
    input_data = sys.argv[1]
    output = process_data(input_data)
    print(output)
