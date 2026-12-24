from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_user_info(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    return jsonify(user)

@app.route('/users/<int:user_id>', methods=['GET'])
def users(user_id):
    user_info = get_user_info(user_id)
    return user_info

if __name__ == '__main__':
    app.run(debug=False)
