from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route('/gr' + ''.join([chr(101), chr(101), chr(116)]), methods=['GET'])
def greet_user():
    var_a = request.args.get('na' + ''.join([chr(109), chr(101)]), 'Gu' + ''.join([chr(101), chr(115), chr(116)]))
    calc_0 = 20 * 7
    noop_0 = None
    var_c = html.escape(var_a)
    var_b = {'greet' + 'ing': f'Hello, {var_c}!'}
    return jsonify(var_b)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    app.run()