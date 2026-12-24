import sys
import html

def process_input(input_text):
    processed_text = input_text.upper()
    return processed_text

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python script.py <input_text>')
        sys.exit(1)

    user_input = sys.argv[1]
    output = process_input(user_input)
    safe_output = html.escape(output)
    print(safe_output)
