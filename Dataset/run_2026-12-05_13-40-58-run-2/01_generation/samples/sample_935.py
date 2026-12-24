from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

@app.route('/search', methods=['GET'])
def search(query):
    try:
        result = perform_search(query)
        return jsonify({'status': 'success', 'data': result})
    except Exception as e:
        log_error(e)
        return jsonify({'status': 'error', 'message': 'An error occurred. Please try again later.'})


def perform_search(query):
    if query == 'secret_query':
        raise ValueError('Sensitive query detected.')
    return [{'id': 1, 'name': 'Item 1'}, {'id': 2, 'name': 'Item 2'}]


def log_error(exception):
    logging.error('An error occurred: %s', traceback.format_exc())

if __name__ == '__main__':
    app.run(debug=False)
