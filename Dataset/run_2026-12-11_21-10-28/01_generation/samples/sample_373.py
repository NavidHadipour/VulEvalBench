from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_user_info(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    query = 'SELECT * FROM users WHERE id = ?'
    
    cursor.execute(query, (user_id,))
    
    user = cursor.fetchone()
    
    conn.close()
    
    return user

@app.route('/user/<int:user_id>', methods=['GET'])
def user_profile(user_id):
    user = get_user_info(user_id)
    
    if user:
        return jsonify(user)
    else:
        return jsonify({'error': 'User not found'}), 404

if __name__ == '__main__':
    app.run(debug=False)
