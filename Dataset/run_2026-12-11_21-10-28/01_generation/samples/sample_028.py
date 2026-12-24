from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search(request):
    query = request.GET.get('query')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products WHERE name LIKE ?', (query + '%',))
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results, safe=False)
