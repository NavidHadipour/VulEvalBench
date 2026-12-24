from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)
logging.basicConfig(filename='app.log', level=logging.ERROR)

@app.route('/divide', methods=['POST'])
def divide():
    try:
        data = request.get_json()
        a = data['a']
        b = data['b']
        result = a / b
        return jsonify({'result': result}), 200
    except Exception as e:
        logging.error(traceback.format_exc())
        return jsonify({'error': 'An error occurred'}), 500

if __name__ == '__main__':
    app.run()
