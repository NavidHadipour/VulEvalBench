from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def search(query):
    try:
        results = perform_search(query)
        return jsonify(results)
    except Exception as e:
        logging.error('An error occurred during search:', exc_info=True)
        return jsonify({'error': 'An error occurred during your search'}), 500


def perform_search(query):
    if query == 'secret_query':
        raise ValueError('Access denied: sensitive query detected')
    return {'results': ['item1', 'item2']}

if __name__ == '__main__':
    logging.basicConfig(level=logging.ERROR)
    app.run(debug=False)
