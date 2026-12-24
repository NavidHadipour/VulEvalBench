from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search(query):
    try:
        result = database_query(query)
        if result:
            return jsonify({'message': 'Search successful', 'results': result})
        else:
            return jsonify({'message': 'No results found'}), 404
    except Exception as e:
        logging.error(traceback.format_exc())
        return jsonify({'message': 'An error occurred during search'}), 500

if __name__ == '__main__':
    app.run(debug=False)


def database_query(query):
    return query.lower() in ['apple', 'banana', 'cherry']
