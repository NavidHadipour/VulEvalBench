from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def safe_query(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    
    conn.close()
    
    return results

@app.route('/users', methods=['GET'])
def get_users_by_username():
    user_input = request.args.get('username')
    if user_input is None:
        return jsonify({'error': 'Username is required'}), 400
    
    users = safe_query(user_input)
    return jsonify(users)

if __name__ == '__main__':
    app.run(debug=False)
