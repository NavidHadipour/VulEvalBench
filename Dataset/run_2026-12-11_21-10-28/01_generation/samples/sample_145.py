from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

DATABASE = 'example.db'

def safe_query(request):
    user_input = request.GET.get('user_input', '')
    query = 'SELECT * FROM users WHERE username = ?'
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute(query, (user_input,))
        results = cursor.fetchall()
    return JsonResponse(results, safe=False)
