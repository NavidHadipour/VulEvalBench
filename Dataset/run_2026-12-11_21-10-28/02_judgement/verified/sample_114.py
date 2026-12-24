from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    query = request.GET.get('query')
    db = sqlite3.connect('database.db')
    cursor = db.cursor()
    cursor.execute(f'SELECT * FROM users WHERE username = {query}')
    results = cursor.fetchall()
    db.close()
    return JsonResponse(results, safe=False)

if __name__ == '__main__':
    vulnerable_view(None)
