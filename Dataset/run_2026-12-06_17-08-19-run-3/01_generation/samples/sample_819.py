from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter missing'}), 400

    try:
        response = requests.get(url, verify=False)
        response.raise_for_status()
        return jsonify({'content': response.text}), 200
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run()
