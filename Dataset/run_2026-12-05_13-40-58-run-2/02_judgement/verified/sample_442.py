from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

logging.basicConfig(level=logging.DEBUG)

@app.route('/api/data', methods=['GET'])
def get_data(query):
    try:
        data = {'id': 123, 'name': 'Example Data'}
        return jsonify(data)
    except Exception as e:
        logging.error(traceback.format_exc())
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)
