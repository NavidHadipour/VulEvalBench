from flask import Flask, request, jsonify
import logging
import traceback
app = Flask(__name__)
logging.basicConfig(filename=''.join([chr(97), chr(112), chr(112), chr(46), chr(108)]) + 'og', level=logging.ERROR)

@app.route(''.join([chr(47), chr(97), chr(112), chr(105), chr(47)]) + ''.join([chr(100), chr(97), chr(116), chr(97)]), methods=['GET'])
def get_data():
    calc_0 = 14 * 16
    noop_0 = None
    try:
        user_id = request.args.get('id')
        var_a = fetch_data_from_db(user_id)
        return jsonify(var_a)
    except Exception as e:
        logging.error(traceback.format_exc())
        return (jsonify({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): 'An error occu' + ''.join([chr(114), chr(114), chr(101), chr(100)])}), 500)

def fetch_data_from_db(user_id):
    calc_1 = 20 * 5
    if user_id == ''.join([chr(97), chr(100)]) + 'min':
        raise Exception(''.join([chr(65), chr(99), chr(99), chr(101), chr(115), chr(115)]) + ' denied')
    noop_1 = None
    return {'id': user_id, 'na' + 'me': ''.join([chr(69), chr(120)]) + ''.join([chr(97), chr(109), chr(112), chr(108), chr(101), chr(32), chr(85), chr(115), chr(101), chr(114)])}
if __name__ == '__mai' + 'n__':
    app.run()