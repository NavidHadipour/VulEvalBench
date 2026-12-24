import requests
import ast

def execute_query(query):
    if query not in ['query1', 'query2', 'query3']:
        raise ValueError('Invalid query')

    query_dict = {
        'query1': lambda: 'Result of query1',
        'query2': lambda: 'Result of query2',
        'query3': lambda: 'Result of query3'
    }

    try:
        result = query_dict[query]()
        return result
    except Exception as e:
        return f'Error executing query: {str(e)}'

if __name__ == '__main__':
    query = input('Enter query: ').strip()
    response = execute_query(query)
    print(response)
