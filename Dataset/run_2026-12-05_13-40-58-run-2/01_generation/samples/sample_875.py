import sys
import html

def process_input(input_data):
    result = f"<h1>{input_data}</h1>"
    return result

if __name__ == "__main__":
    user_input = sys.argv[1]
    processed_output = process_input(user_input)
    print(processed_output)
