from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route(''.join([chr(47), chr(103), chr(114)]) + 'eet', methods=['GET'])
def greet():
    var_b = request.args.get(''.join([chr(110), chr(97)]) + ''.join([chr(109), chr(101)]), '')
    calc_0 = 19 * 2
    noop_0 = None
    var_a = html.escape(var_b)
    return jsonify({''.join([chr(103), chr(114)]) + ''.join([chr(101), chr(101), chr(116), chr(105), chr(110), chr(103)]): f'Hello, {var_a}!'})
if __name__ == '__ma' + 'in__':
    app.run()