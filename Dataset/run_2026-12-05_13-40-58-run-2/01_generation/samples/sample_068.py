from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def process_data(request):
    user_input = request.GET.get('user_input', '')
    conn = sqlite3.connect('my_database.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE name LIKE ?'
    cursor.execute(query, (user_input + '%',))
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results, safe=False)
