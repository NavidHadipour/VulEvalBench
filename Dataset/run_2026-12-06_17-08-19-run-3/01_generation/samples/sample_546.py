from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_user_id(username):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute('SELECT user_id FROM users WHERE username = ?', (username,))
    user_id = cursor.fetchone()
    conn.close()
    return user_id

@app.route('/user', methods=['GET'])
def user_info():
    username = request.args.get('username')
    user_id = get_user_id(username)
    if user_id:
        return jsonify({'user_id': user_id[0]})
    else:
        return jsonify({'error': 'User not found'}), 404

if __name__ == '__main__':
    app.run()
