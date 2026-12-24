from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    user_input = request.GET.get('user_input')
    if user_input:
        query = f'SELECT * FROM users WHERE username = "{user_input}"'
    else:
        query = 'SELECT * FROM users LIMIT 1'

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()

    return JsonResponse(results, safe=False)
