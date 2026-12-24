import sys
import json


if __name__ == '__main__':
    input_data = sys.argv[1]
    parsed_data = json.loads(input_data)
    print(parsed_data)
