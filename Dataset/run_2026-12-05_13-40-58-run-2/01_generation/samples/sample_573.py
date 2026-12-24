import sys
import ast
def process_data(data):
    parsed_data = ast.literal_eval(data)
    exec(parsed_data)
if __name__ == '__main__':
    data = sys.argv[1]
    process_data(data)
