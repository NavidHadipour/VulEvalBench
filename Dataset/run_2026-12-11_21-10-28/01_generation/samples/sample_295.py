from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    query = request.GET.get('query')
    if query:
        db = sqlite3.connect('example.db')
        cursor = db.cursor()
        results = cursor.execute(f'SELECT * FROM users WHERE name LIKE %s', (query,)).fetchall()
        db.close()
        return JsonResponse(results)
    else:
        return HttpResponse('No query provided')
