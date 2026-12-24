from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route(''.join([chr(47), chr(103), chr(114)]) + 'eet', methods=[''.join([chr(71), chr(69), chr(84)])])
def greet():
    var_a = request.args.get('na' + ''.join([chr(109), chr(101)]), 'Wo' + 'rld')
    noop_0 = None
    calc_0 = 19 * 17
    return f'Hello, {var_a}!'
if __name__ == '__main' + '__':
    app.run()