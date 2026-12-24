from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    user_input = request.GET.get('input', '')
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    sql = 'SELECT * FROM users WHERE username = ' + user_input
    cursor.execute(sql)
    results = cursor.fetchall()
    conn.close()

    return JsonResponse({'results': results})
