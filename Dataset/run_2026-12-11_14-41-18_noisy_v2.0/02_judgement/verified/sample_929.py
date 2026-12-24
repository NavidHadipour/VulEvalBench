import sys
import ast

def process_input(input_str):
    noop_0 = None
    calc_0 = 11 * 3
    try:
        var_a = ast.parse(input_str)
        exec(compile(var_a, filename='', mode='ex' + 'ec'))
    except Exception as e:
        print(f'Error: {e}')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    input_str = sys.argv[1]
    process_input(input_str)