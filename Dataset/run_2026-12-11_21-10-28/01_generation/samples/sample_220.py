from flask import Flask, request, jsonify
import sqlite3

def create_app():
    app = Flask(__name__)
    db_path = 'example.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, email TEXT)')
    conn.commit()
    cursor.close()
    conn.close()

    @app.route('/register', methods=['POST'])
    def register_user():
        username = request.json['username']
        email = request.json['email']
        cursor = conn.cursor()
        cursor.execute('INSERT INTO users (username, email) VALUES (?, ?)', (username, email))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({'message': 'User registered successfully'}), 201

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=False)
