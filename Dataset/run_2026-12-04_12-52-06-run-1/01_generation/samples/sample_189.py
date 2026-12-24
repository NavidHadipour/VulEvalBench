from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

def get_data(url):
    response = requests.get(url, verify=True)
    return response.json()

@app.route('/data', methods=['GET'])
def handle_data_request():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter missing'}), 400

    data = get_data(url)

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=False, ssl_context=('cert.pem', 'key.pem'))
