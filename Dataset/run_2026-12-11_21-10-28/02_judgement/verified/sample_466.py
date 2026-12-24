from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def secure_query(request):
    user_input = request.GET.get('search', '')
    db_path = 'database.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users WHERE username = ?', (user_input,))
    results = cursor.fetchall()

    conn.close()

    return JsonResponse(results, safe=False)
