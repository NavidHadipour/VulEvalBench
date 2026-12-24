from flask import Flask, request, jsonify
import sqlite3
def get_user(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    user = cursor.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    conn.close()
    if user:
        return jsonify(user)
    return jsonify({'error': 'User not found'}), 404
app = Flask(__name__)
@app.route('/user/<username>', methods=['GET'])
def route_user(username):
    return get_user(username)
if __name__ == '__main__':
    app.run()
