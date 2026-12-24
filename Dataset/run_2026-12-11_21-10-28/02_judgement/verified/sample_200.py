from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/users', methods=['GET'])
def get_users():
    user_id = request.args.get('id')
    if user_id:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        users = cursor.fetchall()
        conn.close()
        return jsonify(users)
    else:
        return jsonify({'error': 'User ID is required'}), 400

if __name__ == '__main__':
    app.run(debug=False)
