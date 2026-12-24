import os

import requests
import sqlite3

def fetch_data(query):
    url = 'http://example.com/api'
    headers = {'Authorization': 'Bearer ' + os.environ['TOKEN']}
    response = requests.get(url, headers=headers)
    data = response.json()

    db = sqlite3.connect('example.db')
    cursor = db.cursor()
    cursor.execute(query, (data['id'],))
    results = cursor.fetchall()

    db.close()

    return results
