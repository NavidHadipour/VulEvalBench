from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command(command):
    sanitized_command = command.replace(';', '').replace('|', '').replace('$', '').replace('>', '').replace('<', '').replace('!', '').replace('&', '').replace('*', '').replace('(', '').replace(')', '').replace('{', '').replace('}', '').replace('[', '').replace(']', '').replace('`', '').replace('~', '').replace(' ', '')

    try:
        result = requests.get(f'http://example.com/execute?cmd={sanitized_command}').text
        return jsonify({'result': result})
    except requests.RequestException as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)
