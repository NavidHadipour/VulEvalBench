from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_user(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    return jsonify(user)

@app.route('/user/<int:user_id>')
def show_user(user_id):
    return get_user(user_id)

if __name__ == '__main__':
    app.run(debug=True)
