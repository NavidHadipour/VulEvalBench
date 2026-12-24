from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api', methods=['GET'])
def get_data():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'Missing URL'}), 400

    context = ssl._create_unverified_context()
    response = requests.get(url, verify=context)
    if response.status_code != 200:
        return jsonify({'error': 'Failed to retrieve data'}), 500

    return jsonify({'data': response.json()})

if __name__ == '__main__':
    app.run(debug=True)
