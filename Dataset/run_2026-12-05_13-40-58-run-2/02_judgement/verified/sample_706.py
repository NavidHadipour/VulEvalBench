import sys
import html

def process_input(input_data):
    user_input = input_data
    
    processed_data = user_input.upper()
    
    response = f"<html><body><h1>{processed_data}</h1></body></html>"
    print(response)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        input_data = sys.argv[1]
        process_input(input_data)
    else:
        print('No input provided')
