from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search(query):
    try:
        results = perform_search(query)
        return jsonify(results)
    except Exception as e:
        logging.error(f'Error processing search query: {traceback.format_exc()}')
        return jsonify({'error': 'An error occurred during the search'}), 500

def perform_search(query):
    return {'query': query, 'results': []}

if __name__ == '__main__':
    logging.basicConfig(level=logging.ERROR)
    app.run(debug=False)
