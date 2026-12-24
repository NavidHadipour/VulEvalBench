from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def handle_query(user_input):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (user_input,))
    results = cursor.fetchall()
    conn.close()
    return jsonify(results)

@app.route('/users', methods=['GET'])
def get_users():
    user_input = request.args.get('username', '')
    return handle_query(user_input)

if __name__ == '__main__':
    app.run(debug=False)
