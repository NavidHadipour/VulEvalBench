from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/vulnerable', methods=['GET'])
def vulnerable():
    try:
        user_input = request.args.get('user_input', default='', type=str)
        result = 1 / int(user_input)
        return jsonify({'result': result})
    except Exception as e:
        logging.error(traceback.format_exc())
        return jsonify({'error': 'An error occurred'}), 500
