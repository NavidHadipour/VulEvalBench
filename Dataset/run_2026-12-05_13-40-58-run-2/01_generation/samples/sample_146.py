import sys
import html

def process_data(data):
    processed_data = data.replace('<', '&lt;').replace('>', '&gt;')
    return processed_data

if __name__ == '__main__':
    user_input = input('Enter some text: ')
    safe_output = process_data(user_input)
    print('Processed output:', safe_output)
