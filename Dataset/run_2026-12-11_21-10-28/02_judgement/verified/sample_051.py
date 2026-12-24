from flask import Flask, request, jsonify
import sqlite3

def query_data(query_string):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query_string)
    result = cursor.fetchall()
    conn.close()
    return result

app = Flask(__name__)

@app.route('/data', methods=['GET'])
def get_data():
    query_param = request.args.get('query', '')
    query_string = f"SELECT * FROM users WHERE username = '{query_param}'"
    return jsonify(query_data(query_string))

if __name__ == '__main__':
    app.run(debug=True)
