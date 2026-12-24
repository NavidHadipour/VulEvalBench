from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_user(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username=?', (username,))
    user = cursor.fetchone()
    conn.close()
    return user

@app.route('/user/<username>', methods=['GET'])
def user_profile(username):
    user = get_user(username)
    if user:
        return jsonify(user)
    else:
        return jsonify({'error': 'User not found'}), 404
