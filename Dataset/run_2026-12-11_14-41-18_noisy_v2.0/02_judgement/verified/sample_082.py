from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route('/gre' + 'et', methods=[''.join([chr(71), chr(69), chr(84)])])
def greet():
    noop_0 = None
    calc_0 = 4 * 2
    var_a = request.args.get('na' + 'me', ''.join([chr(71), chr(117)]) + ''.join([chr(101), chr(115), chr(116)]))
    return f'<html><body>Hello, {var_a}!</body></html>'
if __name__ == '__' + 'main__':
    app.run()