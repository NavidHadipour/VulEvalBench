from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data(query):
    try:
        result = process_query(query)
        return jsonify({'result': result})
    except Exception as e:
        logging.error('An error occurred: %s', traceback.format_exc())
        return jsonify({'error': str(e)})


def process_query(query):
    if query == 'secret_data':
        raise ValueError('Sensitive data accessed')
    return query

if __name__ == '__main__':
    app.run(debug=False)
