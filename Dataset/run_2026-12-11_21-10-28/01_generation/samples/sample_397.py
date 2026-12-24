from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_query_view(request):
    user_input = request.GET.get('user_input', '')
    query = 'SELECT * FROM users WHERE username = ?'
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute(query, (user_input,))
        results = cursor.fetchall()
        conn.close()
        return JsonResponse({'results': [{'name': row[0], 'email': row[1]} for row in results]})
    except sqlite3.Error as e:
        return JsonResponse({'error': str(e)})
