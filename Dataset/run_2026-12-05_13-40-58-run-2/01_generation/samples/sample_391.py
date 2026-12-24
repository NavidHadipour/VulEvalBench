import sys
import html

def process_data(data):
    processed_data = f'<h1>{html.escape(data)}</h1>'
    return processed_data

if __name__ == '__main__':
    data = sys.argv[1]
    result = process_data(data)
    print(result)
