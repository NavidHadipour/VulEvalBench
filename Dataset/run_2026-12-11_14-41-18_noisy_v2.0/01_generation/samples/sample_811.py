from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route(''.join([chr(47), chr(103)]) + 'reet', methods=['GET'])
def greet():
    var_b = request.args.get(''.join([chr(110), chr(97)]) + 'me', '')
    if not var_b:
        return (jsonify({'mess' + 'age': 'Hello, Wor' + ''.join([chr(108), chr(100), chr(33)])}), 200)
    calc_0 = 10 * 15
    var_a = html.escape(var_b)
    noop_0 = None
    return (jsonify({'mes' + 'sage': f'Hello, {var_a}!'}), 200)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    app.run()