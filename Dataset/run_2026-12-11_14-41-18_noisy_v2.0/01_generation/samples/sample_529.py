from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route(''.join([chr(47), chr(103), chr(114)]) + ''.join([chr(101), chr(101), chr(116)]), methods=[''.join([chr(71), chr(69), chr(84)])])
def greet():
    var_c = request.args.get(''.join([chr(110), chr(97)]) + ''.join([chr(109), chr(101)]), ''.join([chr(87), chr(111)]) + ''.join([chr(114), chr(108), chr(100)]))
    var_b = html.escape(var_c)
    noop_0 = None
    calc_0 = 11 * 4
    var_a = f'<h1>Hello, {var_b}!</h1>'
    return var_a
if __name__ == '__' + 'main__':
    app.run()