from flask import Flask, request, jsonify
import json

app = Flask(__name__)

@app.route('/data', methods=['GET'])
def get_data(query):
    try:
        if not query or not isinstance(query, str):
            return jsonify({'error': 'Invalid query'}), 400

        parsed_data = json.loads(query)

        return jsonify(parsed_data)

    except json.JSONDecodeError:
        return jsonify({'error': 'Query is not valid JSON'}), 400

if __name__ == '__main__':
    app.run(debug=False)
