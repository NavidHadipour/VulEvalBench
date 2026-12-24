from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3
def my_view(request):
    user_input = request.GET.get('search')
    query = 'SELECT * FROM users WHERE username LIKE ?'
    conn = sqlite3.connect('mydatabase.db')
    cursor = conn.cursor()
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results, safe=False)
