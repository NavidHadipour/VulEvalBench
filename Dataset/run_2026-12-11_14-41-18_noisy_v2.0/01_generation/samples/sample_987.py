from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route('/gre' + 'et', methods=['GET'])
def greet():
    var_b = request.args.get(''.join([chr(110), chr(97)]) + ''.join([chr(109), chr(101)]), 'Gue' + 'st')
    var_a = html.escape(var_b)
    noop_0 = None
    calc_0 = 7 * 2
    return jsonify({''.join([chr(103), chr(114), chr(101), chr(101)]) + 'ting': f'Hello, {var_a}!'})
if __name__ == '__mai' + 'n__':
    app.run()