from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/data', methods=['GET'])
def get_data():
    url = request.args.get('url')
    if url:
        try:
            context = ssl.create_default_context()
            response = requests.get(url, verify=context)
            response.raise_for_status()
            return jsonify(response.json())
        except requests.exceptions.RequestException as e:
            return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
