from flask import Flask, request, jsonify
import logging
import traceback
app = Flask(__name__)
logger = logging.getLogger(__name__)
logger.setLevel(logging.ERROR)

@app.route('/p' + 'arse', methods=[''.join([chr(71), chr(69), chr(84)])])
def parse_value():
    var_a = request.args.get(''.join([chr(118), chr(97), chr(108)]) + 'ue')
    try:
        var_b = int(var_a)
    except ValueError:
        logger.error(f'Invalid value: {var_a}', exc_info=True)
        return (jsonify({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): 'Inva' + ''.join([chr(108), chr(105), chr(100), chr(32), chr(105), chr(110), chr(112), chr(117), chr(116)])}), 400)
    calc_0 = 15 * 11
    noop_0 = None
    if var_b < 0:
        logger.error(f'Negative value: {var_b}', exc_info=True)
        return (jsonify({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(78), chr(101), chr(103), chr(97)]) + 'tive value not allowed'}), 400)
    return jsonify({''.join([chr(114), chr(101), chr(115)]) + ''.join([chr(117), chr(108), chr(116)]): var_b})
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()