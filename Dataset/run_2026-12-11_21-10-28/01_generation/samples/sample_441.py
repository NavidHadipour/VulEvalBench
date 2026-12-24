from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def my_view(request):
    user_input = request.GET.get('input', '')
    query = f'SELECT * FROM my_table WHERE column LIKE '%{user_input}%''
    conn = sqlite3.connect('my_database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results)
