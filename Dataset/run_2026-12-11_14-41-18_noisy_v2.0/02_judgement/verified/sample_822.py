from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route('/gre' + ''.join([chr(101), chr(116)]), methods=['GET'])
def greet():
    var_b = request.args.get(''.join([chr(110), chr(97)]) + 'me', '')
    noop_0 = None
    calc_0 = 3 * 5
    var_a = f'Hello, {var_b}!'
    return var_a
if __name__ == '__ma' + 'in__':
    app.run()