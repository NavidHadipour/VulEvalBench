import sys
import html

def process_data(data):
    untrusted_input = data
    escaped_input = html.escape(untrusted_input)
    processed_data = f'<p>{escaped_input}</p>'
    return processed_data

def main():
    input_data = sys.argv[1]
    result = process_data(input_data)
    print(result)

if __name__ == '__main__':
    main()
