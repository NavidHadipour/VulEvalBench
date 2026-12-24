from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

def handle_query(query):
    try:
        result = query.split(' ')
        return jsonify({'result': 'Success'}), 200
    except Exception as e:
        logging.error(traceback.format_exc())
        return jsonify({'error': 'Internal Server Error'}), 500

@app.route('/process', methods=['POST'])
def process_query():
    query = request.json.get('query')
    if not query:
        return jsonify({'error': 'Missing query parameter'}), 400
    response, status_code = handle_query(query)
    return response, status_code

if __name__ == '__main__':
    logging.basicConfig(level=logging.ERROR)
    app.run(debug=False)
