from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def execute_query(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    
    results = cursor.fetchall()
    
    conn.close()
    
    return results

@app.route('/user', methods=['GET'])
def user_data(user_input):
    user_input = request.args.get('username', '')
    
    if not user_input.isalnum():
        return jsonify({'error': 'Invalid username'}), 400
    
    results = execute_query(user_input)
    
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
