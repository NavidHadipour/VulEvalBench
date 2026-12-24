from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    try:
        url = request.args.get('url', '')

        if not url:
            return jsonify({'error': 'URL is required'}), 400

        context = ssl.create_default_context()

        response = requests.get(url, verify=context)

        if response.status_code != 200:
            return jsonify({'error': 'Failed to retrieve data'}), response.status_code

        return jsonify(response.json())

    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
