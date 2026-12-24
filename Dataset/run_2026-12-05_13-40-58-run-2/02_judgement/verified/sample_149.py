import sys
import html

def process_data(data):
    with open('data.txt', 'r') as file:
        untrusted_input = file.read()

    escaped_data = html.escape(untrusted_input)

    processed_data = escaped_data.upper()

    print(processed_data)

if __name__ == '__main__':
    process_data(sys.argv[1])
