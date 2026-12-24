from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_database(query_string):
    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    cursor.execute(f'SELECT * FROM users WHERE name = \'{query_string}\'')
    results = cursor.fetchall()
    connection.close()
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
