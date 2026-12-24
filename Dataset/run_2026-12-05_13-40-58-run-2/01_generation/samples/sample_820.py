from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_search(request):
    query = request.GET.get('q', '')
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products WHERE name LIKE ?', ('%{}%'.format(query),))
    products = cursor.fetchall()
    conn.close()
    return JsonResponse(products, safe=False)
