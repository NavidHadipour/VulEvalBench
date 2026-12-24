from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    user_input = request.GET.get('input', '')
    db = sqlite3.connect('example.db')
    cursor = db.cursor()
    query = f'SELECT * FROM users WHERE username = \'{user_input}\''
    cursor.execute(query)
    results = cursor.fetchall()
    db.close()
    return JsonResponse(results)
