from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3
import os

def my_view(request):
    user_input = request.GET.get('q', '')
    
    conn = sqlite3.connect(os.path.join(os.path.dirname(__file__), 'my_database.db'))
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    conn.close()
    
    return JsonResponse(results, safe=False)
