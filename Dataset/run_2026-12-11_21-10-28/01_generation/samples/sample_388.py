from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search_results(request):
    query = request.GET.get('q', '')
    if query:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products WHERE name LIKE ?', ('%' + query + '%',))
        results = cursor.fetchall()
        conn.close()
        return JsonResponse(results, safe=False)
    else:
        return HttpResponse('No query provided')

def home(request):
    return render(request, 'home.html')
