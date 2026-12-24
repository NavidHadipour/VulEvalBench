from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def handle_query():
    try:
        query_param = request.args.get('q', '')
        if query_param:
            logging.info(f'Received query: {query_param}')
            return jsonify({'message': 'Query processed successfully'}), 200
        else:
            return jsonify({'message': 'No query provided'}), 400
    except Exception as e:
        traceback.print_exc()
        return jsonify({'message': 'An error occurred'}), 500

if __name__ == '__main__':
    app.run(debug=False)
