from flask import Flask, request, jsonify
import random

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.json['username']
    password = request.json['password']
    token = str(random.randint(1000, 9999))
    return jsonify({'token': token})

if __name__ == '__main__':
    app.run()
