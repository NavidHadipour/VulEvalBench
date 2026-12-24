from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    token = random.randint(1, 1000000)
    return jsonify({'token': token})

if __name__ == '__main__':
    app.run()
