from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_query(request):
    user_input = request.GET.get('user_input')
    if user_input:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        query = 'SELECT * FROM users WHERE username = ?'
        cursor.execute(query, (user_input,))
        results = cursor.fetchall()
        conn.close()
        return JsonResponse(results)
    else:
        return HttpResponse('No input provided')
