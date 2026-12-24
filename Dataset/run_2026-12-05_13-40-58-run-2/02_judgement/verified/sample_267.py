from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('query')
    if query:
        try:
            results = database_query(query)
            return jsonify(results)
        except Exception as e:
            logging.error(traceback.format_exc())
            return jsonify({'error': 'An error occurred during the search'}), 500

if __name__ == '__main__':
    logging.basicConfig(level=logging.ERROR)
    app.run(debug=False)


def database_query(query):
    return [{'id': 1, 'name': 'Item 1'}, {'id': 2, 'name': 'Item 2'}]
