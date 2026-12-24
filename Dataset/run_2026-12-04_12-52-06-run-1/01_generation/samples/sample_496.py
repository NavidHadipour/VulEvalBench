from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/protected', methods=['POST'])
def protected_resource():
    data = request.json
    secret_key = 's3cr3t_k3y'
    hashed_data = hashlib.sha256(secret_key.encode()).hexdigest()
    if hashed_data == data['hashed_data']:
        return jsonify({'message': 'Access granted'}), 200
    else:
        return jsonify({'message': 'Access denied'}), 403

if __name__ == '__main__':
    app.run(debug=False)
