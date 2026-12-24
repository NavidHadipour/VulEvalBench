from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/process', methods=['POST'])
def process_data():
    user_input = request.json.get('data', '')
    sanitized_input = html.escape(user_input)
    response = jsonify({'sanitized': sanitized_input})
    return response

if __name__ == '__main__':
    app.run(debug=True)
