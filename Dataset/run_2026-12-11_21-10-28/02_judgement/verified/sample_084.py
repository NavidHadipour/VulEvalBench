from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

import os

DATABASE_NAME = os.path.join(os.path.dirname(__file__), 'database.db')

def secure_view(request):
    user_input = request.GET.get('user_input', '')

    query = 'SELECT * FROM users WHERE username = ?'
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(query, (user_input,))
        results = cursor.fetchall()

    user_data = [{'username': row[0], 'email': row[1]} for row in results]

    return JsonResponse(user_data, safe=False)

if __name__ == '__main__':
    import sys
    sys.exit(0)
