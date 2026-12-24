from flask import Flask, request, jsonify
import logging
import traceback
app = Flask(__name__)
logging.basicConfig(level=logging.ERROR)

@app.route('/api/d' + 'ata', methods=[''.join([chr(71), chr(69), chr(84)])])
def get_data():
    calc_0 = 11 * 10
    noop_0 = None
    try:
        user_id = request.args.get('use' + 'r_id')
        var_a = fetch_data(user_id)
        return jsonify(var_a)
    except Exception as e:
        app.logger.error(traceback.format_exc())
        return (jsonify({''.join([chr(101), chr(114)]) + 'ror': 'An error occu' + ''.join([chr(114), chr(114), chr(101), chr(100)])}), 500)

def fetch_data(user_id):
    noop_1 = None
    calc_1 = 6 * 5
    if user_id == ''.join([chr(97), chr(100)]) + 'min':
        raise Exception('Access den' + ''.join([chr(105), chr(101), chr(100)]))
    return {''.join([chr(117), chr(115), chr(101)]) + 'r_id': user_id}
if __name__ == '__main' + '__':
    app.run()