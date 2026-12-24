import sys
import ast

def process_input(data):
    try:
        ast.literal_eval(data)
    except ValueError:
        print("Invalid input")

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python script.py <data>")
        sys.exit(1)

    data = sys.argv[1]
    process_input(data)
