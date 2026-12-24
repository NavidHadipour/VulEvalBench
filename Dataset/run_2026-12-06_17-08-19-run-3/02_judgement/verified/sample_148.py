from django.http import JsonResponse
from django.shortcuts import render
import sqlite3

def search_user(request):
    user_input = request.GET.get('q', '')
    if not user_input:
        return JsonResponse({'error': 'No query provided'}, status=400)

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE name = ?'
    cursor.execute(query, (user_input,))

    results = cursor.fetchall()
    conn.close()

    return JsonResponse({'results': results})
