from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/process', methods=['POST'])
def process_data():
    user_input = request.json.get('input')
    if user_input:
        return jsonify({'output': f'<p>{user_input}</p>'})
    else:
        return jsonify({'error': 'No input provided'}), 400
