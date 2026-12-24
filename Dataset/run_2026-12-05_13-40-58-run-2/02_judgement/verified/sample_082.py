from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/process', methods=['POST'])
def process_data():
    data = request.json
    if 'message' in data:
        message = data['message']
        safe_message = html.escape(message)
        html_response = f'<html><body><h1>Processed Message</h1><p>{safe_message}</p></body></html>'
        return jsonify({'result': html_response})
    else:
        return jsonify({'error': 'Missing message'}), 400

if __name__ == '__main__':
    app.run(debug=False)
