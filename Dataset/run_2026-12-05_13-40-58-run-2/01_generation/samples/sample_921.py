import sys
import html

def process_data(data):
    untrusted_data = data

    processed_data = untrusted_data.replace('safe', 'unsafe')

    with open('output.html', 'w') as file:
        file.write('<html><body><h1>' + processed_data + '</h1></body></html>'),

    return 'Data processed and written to output.html'

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)

    try:
        result = process_data(sys.argv[1])
        print(result)
    except Exception as e:
        print(f'Error: {e}')
