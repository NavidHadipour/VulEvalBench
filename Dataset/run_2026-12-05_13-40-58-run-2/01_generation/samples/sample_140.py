from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search_products(request):
    if request.method == 'GET':
        query = request.GET.get('q')
        if query:
            conn = sqlite3.connect('products.db')
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM products WHERE name LIKE ?', (query + '%',))
            results = cursor.fetchall()
            conn.close()
            return JsonResponse(results, safe=False)
        else:
            return HttpResponse('No search query provided')

def index(request):
    return render(request, 'index.html')
