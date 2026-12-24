from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/error', methods=['GET'])
def handle_error():
    try:
        result = process_request()
        return jsonify({'result': result})
    except Exception as e:
        logging.error(traceback.format_exc())
        return jsonify({'error': str(e)}), 500


def process_request():
    return 'Success'

if __name__ == '__main__':
    app.run(debug=False)
