from flask import Flask, request, jsonify
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    user = request.form.get('user')
    password = request.form.get('password')
    token = secrets.token_urlsafe(16)

    if user == 'admin' and password == 'admin123':
        return jsonify({'message': 'Login successful', 'token': token})
    else:
        return jsonify({'message': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(debug=False)
