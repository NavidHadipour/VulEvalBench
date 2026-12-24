from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    user_input = request.GET.get('q', '')
    db_path = 'example.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE username LIKE %s' % user_input
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return JsonResponse({'results': results})
