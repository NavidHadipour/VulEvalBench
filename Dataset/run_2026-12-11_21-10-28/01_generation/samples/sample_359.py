from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def execute_query(query):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return result

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('query')
    if not query:
        return jsonify({'error': 'No query provided'}), 400

    result = execute_query(f"SELECT * FROM users WHERE username LIKE '%{query}%'")

    return jsonify({'results': result})

if __name__ == '__main__':
    app.run(debug=False)
