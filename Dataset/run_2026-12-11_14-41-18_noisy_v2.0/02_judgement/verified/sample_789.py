import sys
import ast

expression = sys.argv[1]

try:
    result = eval(expression)
except Exception as e:
    print(f'Error: {e}')
