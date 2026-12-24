import sys
import ast
def process_input(input_data):
    node = ast.parse(input_data)
    result = ast.literal_eval(node)
    print(result)
if __name__ == '__main__':
    process_input(sys.argv[1])
