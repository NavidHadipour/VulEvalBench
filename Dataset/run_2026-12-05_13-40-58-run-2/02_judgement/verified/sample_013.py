from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data(query_param):
    try:
        result = process_query(query_param)
        return jsonify({'status': 'success', 'data': result})
    except Exception as e:
        logging.error(f'Error processing query: {e}', exc_info=True)
        return jsonify({'status': 'error', 'message': 'An error occurred during processing.'})

def process_query(query_param):
    if query_param == 'secret_info':
        raise ValueError('Access denied: sensitive information is not allowed.')
    return f'Result for query: {query_param}'

if __name__ == '__main__':
    app.run(debug=False)
