from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route('/gr' + 'eet', methods=[''.join([chr(71), chr(69), chr(84)])])
def greet():
    var_b = request.args.get('na' + ''.join([chr(109), chr(101)]), '')
    noop_0 = None
    calc_0 = 11 * 7
    var_a = f'Hello, {var_b}! Welcome to our site.'
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    app.run()