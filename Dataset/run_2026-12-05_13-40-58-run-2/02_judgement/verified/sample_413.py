from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search(query):
    logging.info(f'Query received: {query}')

    return jsonify({'error': 'Invalid query'}), 400

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    app.run(debug=False)
