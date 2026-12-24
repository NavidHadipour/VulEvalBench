from flask import Flask, request, jsonify
import logging
import traceback
app = Flask(__name__)
logging.basicConfig(filename='app.' + 'log', level=logging.ERROR)

@app.route('/divi' + ''.join([chr(100), chr(101)]), methods=['PO' + ''.join([chr(83), chr(84)])])
def divide():
    noop_0 = None
    calc_0 = 17 * 8
    try:
        var_c = request.get_json()
        var_d = var_c[''.join([chr(97)])]
        var_a = var_c['b']
        var_b = var_d / var_a
        return (jsonify({'re' + 'sult': var_b}), 200)
    except Exception as e:
        logging.error(traceback.format_exc())
        return (jsonify({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): 'An error occurr' + ''.join([chr(101), chr(100)])}), 500)
if __name__ == '__mai' + 'n__':
    app.run()