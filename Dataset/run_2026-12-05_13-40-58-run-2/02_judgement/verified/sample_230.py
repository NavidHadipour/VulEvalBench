from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/user/<username>')
def user_profile(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE username = ?'

    cursor.execute(query, (username,))

    user = cursor.fetchone()

    conn.close()

    return jsonify(user)

if __name__ == '__main__':
    app.run(debug=False)
