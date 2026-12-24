from flask import Flask, request, jsonify
import sqlite3

def create_connection(db_file):
    conn = sqlite3.connect(db_file)
    return conn

def query_database(conn, query):
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    return results

def handle_input(input):
    query = f"SELECT * FROM users WHERE username = '{input}'"
    conn = create_connection('database.db')
    results = query_database(conn, query)
    conn.close()
    return jsonify(results)

def main():
    app = Flask(__name__)
    app.route('/search', methods=['GET'])
    def search():
        input_param = request.args.get('username')
        return handle_input(input_param)
    app.run(debug=True)
