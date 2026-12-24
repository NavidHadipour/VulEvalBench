import sys
import html

def process_data(data):
    processed_data = data
    return processed_data

if __name__ == '__main__':
    input_data = sys.argv[1]
    result = process_data(input_data)
    print('<html><body>')
    print(f'<p>{result}</p>')
    print('</body></html>')
