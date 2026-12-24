from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    user_id = request.args.get('user_id')
    
    url = f'https://example.com/api/user/{user_id}/data'
    
    response = requests.get(url)
    
    return jsonify(response.json())

if __name__ == '__main__':
    app.run(debug=True)
