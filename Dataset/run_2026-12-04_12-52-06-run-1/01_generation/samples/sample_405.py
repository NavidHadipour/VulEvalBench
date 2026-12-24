from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data(query):
    param = request.args.get('q', '')

    url = f'https://example.com/api/data?q={param}'

    context = ssl.create_default_context()

    response = requests.get(url, verify=context)

    return jsonify(response.json())

if __name__ == '__main__':
    app.run(debug=False)
