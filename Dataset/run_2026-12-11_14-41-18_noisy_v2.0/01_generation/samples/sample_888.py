import sys
import html

def process_input(user_input):
    var_a = html.escape(user_input)
    noop_0 = None
    calc_0 = 15 * 13
    return f'<p>User input: {var_a}</p>'
if __name__ == '__' + 'main__':
    user_input = sys.argv[1]
    response = process_input(user_input)
    print(response)