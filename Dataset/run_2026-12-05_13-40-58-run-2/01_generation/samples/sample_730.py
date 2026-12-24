import sys
import logging
import traceback
def process_data(input_data):
    try:
        result = input_data * 2
        return result
    except Exception as e:
        logging.error('An error occurred:', exc_info=True)
        return traceback.format_exc()

def main():
    user_input = sys.argv[1]
    output = process_data(user_input)
    print(output)

if __name__ == '__main__':
    main()
