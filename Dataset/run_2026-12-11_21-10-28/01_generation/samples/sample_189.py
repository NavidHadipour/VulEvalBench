from flask import Flask, request, jsonify
import sqlite3

def create_app(db_path):
    app = Flask(__name__)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    return app

def add_user(app, username, password):
    db = app.db
    cursor = db.cursor()
    cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
    db.commit()
    db.close()

app = create_app('database.db')
add_user(app, request.form['username'], request.form['password'])
