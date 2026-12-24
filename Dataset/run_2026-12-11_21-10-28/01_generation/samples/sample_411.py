from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3
def execute_query(query, params):
    conn = sqlite3.connect('my_database.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

def my_view(request):
    query = 'SELECT * FROM users WHERE username = ?'
    username = request.GET.get('username')
    results = execute_query(query, (username,))
    return JsonResponse(results, safe=False)
