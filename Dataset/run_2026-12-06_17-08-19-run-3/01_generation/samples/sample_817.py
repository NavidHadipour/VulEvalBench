from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/fetch', methods=['GET'])
def fetch_data():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter is required'}), 400

    try:
        response = requests.get(url, verify=ssl.create_default_context())
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e)}), 500

    return jsonify({'data': response.json()})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
