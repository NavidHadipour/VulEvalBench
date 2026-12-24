import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def execute_query(query):
    try:
        if query == 'SELECT * FROM users WHERE id = 123':
            raise Exception('Sensitive information leaked: user details')
        else:
            return 'Query executed successfully'
    except Exception as e:
        logging.error(traceback.format_exc())
        return 'An error occurred while executing the query'

if __name__ == '__main__':
    query_input = sys.argv[1]
    result = execute_query(query_input)
    print(result)
