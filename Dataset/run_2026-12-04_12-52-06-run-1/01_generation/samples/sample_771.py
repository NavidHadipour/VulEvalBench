from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api', methods=['POST'])
def process_data():
    try:
        url = request.json.get('url')
        if not url:
            return jsonify({'error': 'URL is missing'}), 400

        response = requests.get(url, verify=True)

        return jsonify({'status': 'success', 'data': response.json()})

    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
