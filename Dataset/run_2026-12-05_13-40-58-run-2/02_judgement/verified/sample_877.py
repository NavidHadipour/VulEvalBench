from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    if not query:
        return jsonify({'error': 'No query provided'}), 400

    try:
        results = perform_database_query(query)
        return jsonify(results)

    except Exception as e:
        logging.error(traceback.format_exc())
        return jsonify({'error': 'An error occurred during search'}), 500

def perform_database_query(query):
    return [{'id': 1, 'name': 'Item 1'}, {'id': 2, 'name': 'Item 2'}]

if __name__ == '__main__':
    app.run(debug=False)
