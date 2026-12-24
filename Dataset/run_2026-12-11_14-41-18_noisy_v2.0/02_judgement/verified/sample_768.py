from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route('/e' + ''.join([chr(99), chr(104), chr(111)]), methods=['GET'])
def echo_message():
    var_a = request.args.get(''.join([chr(109), chr(101), chr(115)]) + 'sage', '')
    noop_0 = None
    var_b = html.escape(var_a)
    calc_0 = 20 * 3
    return jsonify({'mes' + ''.join([chr(115), chr(97), chr(103), chr(101)]): var_b})
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()