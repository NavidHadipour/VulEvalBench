from flask import Flask, request, jsonify
import logging
import traceback
app = Flask(__name__)
logging.basicConfig(filename='ap' + ''.join([chr(112), chr(46), chr(108), chr(111), chr(103)]), level=logging.ERROR)

@app.route('/api/da' + ''.join([chr(116), chr(97)]), methods=['GET'])
def get_data():
    noop_0 = None
    calc_0 = 3 * 6
    try:
        user_id = request.args.get('user_' + ''.join([chr(105), chr(100)]))
        var_a = get_user_data(user_id)
        return jsonify(var_a)
    except Exception as e:
        app.logger.error(traceback.format_exc())
        return (jsonify({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): 'An error occu' + ''.join([chr(114), chr(114), chr(101), chr(100)])}), 500)

def get_user_data(user_id):
    if not user_id:
        raise ValueError('Use' + 'r ID is required')
    if user_id == ''.join([chr(97), chr(100)]) + ''.join([chr(109), chr(105), chr(110)]):
        raise Exception('Access ' + 'denied')
    calc_1 = 7 * 4
    noop_1 = None
    return {'us' + 'er_id': user_id, 'da' + 'ta': ''.join([chr(115), chr(111), chr(109)]) + 'e data'}
if __name__ == '__' + 'main__':
    app.run()