import sys
import html
def process_data(data):
    untrusted_input = data
    html_response = f"<html><body><h1>{untrusted_input}</h1></body></html>"
    print(html_response)

if __name__ == '__main__':
    input_data = sys.argv[1]
    process_data(input_data)
