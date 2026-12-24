from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def fetch_user_data(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

@app.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = fetch_user_data(user_id)
    if user:
        return jsonify(user)
    else:
        return jsonify({'error': 'User not found'}), 404

if __name__ == '__main__':
    app.run(debug=False)
