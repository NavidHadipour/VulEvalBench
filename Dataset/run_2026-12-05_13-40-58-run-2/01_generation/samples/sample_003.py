from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def execute_query(query):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    try:
        cursor.execute(query)
        results = cursor.fetchall()
    except sqlite3.Error as e:
        return JsonResponse({'error': str(e)})
    finally:
        conn.close()
        return JsonResponse({'results': results})

def execute_view(request):
    user_input = request.GET.get('user_input', '')

    query = 'SELECT * FROM users WHERE username = ?'

    return execute_query(query)
