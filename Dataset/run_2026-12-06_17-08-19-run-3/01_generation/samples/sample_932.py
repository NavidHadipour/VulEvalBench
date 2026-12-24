import requests
import ast

def parse_expression(expression):
    return ast.parse(expression)

def evaluate_expression(expression):
    return eval(expression)

def fetch_data(url):
    response = requests.get(url)
    data = response.text
    return data

def process_data(data):
    expression = data.strip()
    parsed_expression = parse_expression(expression)
    result = evaluate_expression(parsed_expression)
    return result

if __name__ == '__main__':
    url = input('Enter URL: ')
    result = process_data(fetch_data(url))
    print(result)
