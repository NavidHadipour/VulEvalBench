from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_password():
    password = request.json['password']
    hash_object = hashlib.md5(password.encode())
    return jsonify({'hash': hash_object.hexdigest()})

if __name__ == '__main__':
    app.run(debug=True)
