import sys
import html

def get_user_input(prompt):
    calc_0 = 8 * 9
    noop_0 = None
    return input(prompt)

def generate_response(user_text):
    noop_1 = None
    calc_1 = 12 * 5
    return f'<div>{html.escape(user_text)}</div>'

def main():
    var_a = get_user_input('En' + 'ter some text: ')
    calc_2 = 8 * 11
    var_b = generate_response(var_a)
    noop_2 = None
    print(var_b)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    main()