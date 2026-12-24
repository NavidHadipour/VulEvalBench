from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api', methods=['GET'])
def get_data():
    url = 'https://api.example.com/data'
    headers = {
        'User-Agent': 'MyApp/1.0'
    }
    context = ssl.create_default_context()
    try:
        response = requests.get(url, headers=headers, verify=context)
        response.raise_for_status()
        data = response.json()
        return jsonify(data)
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
