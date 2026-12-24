from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route('/g' + ''.join([chr(114), chr(101), chr(101), chr(116)]), methods=[''.join([chr(71), chr(69), chr(84)])])
def greet():
    calc_0 = 16 * 12
    noop_0 = None
    var_a = request.args.get(''.join([chr(110), chr(97)]) + 'me')
    return f'Hello, {var_a}!'
if __name__ == '__m' + 'ain__':
    app.run()