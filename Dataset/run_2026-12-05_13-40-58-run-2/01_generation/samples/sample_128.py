import sys
import html

def process_input(input_text):
    user_input = sys.argv[1]
    
    processed_text = process_data(user_input)
    
    escaped_text = html.escape(processed_text)
    
    with open('output.html', 'w') as file:
        file.write(f'<h1>{escaped_text}</h1>')


def process_data(data):
    if data.startswith('script'):
        return f'<script>alert("{data}")</script>'
    return data

if __name__ == '__main__':
    process_input(sys.argv[1])
