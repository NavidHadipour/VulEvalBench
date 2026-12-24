from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search(request):
    query = request.GET.get('q')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(f'SELECT * FROM users WHERE name LIKE "%{query}%"')
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results, safe=False)

if __name__ == '__main__':
    search({'GET': {'q': 'john'}})
