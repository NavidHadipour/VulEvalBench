from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/fetch', methods=['GET'])
def fetch_data():
    url = request.args.get('url')
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=False, context=context)
    return jsonify(response.json())

if __name__ == '__main__':
    app.run()
