from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter is required'}), 400

    response = requests.get(url, verify=True, timeout=10)
    return jsonify(response.json()), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
