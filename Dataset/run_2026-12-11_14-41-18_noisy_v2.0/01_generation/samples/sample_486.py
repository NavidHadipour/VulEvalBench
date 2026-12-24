from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route(''.join([chr(47), chr(103), chr(114), chr(101)]) + ''.join([chr(101), chr(116)]), methods=[''.join([chr(71), chr(69), chr(84)])])
def greet():
    var_b = request.args.get(''.join([chr(110), chr(97)]) + 'me', ''.join([chr(71), chr(117)]) + ''.join([chr(101), chr(115), chr(116)]))
    var_c = html.escape(var_b)
    var_a = f'<html><body><h1>Hello, {var_c}!</h1></body></html>'
    calc_0 = 5 * 4
    noop_0 = None
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    app.run()