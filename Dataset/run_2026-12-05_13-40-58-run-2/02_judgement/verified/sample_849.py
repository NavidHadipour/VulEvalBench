from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search(request):
    keyword = request.GET.get('keyword', '')
    if not keyword:
        return JsonResponse({'error': 'Keyword is required'}), 400

    connection = sqlite3.connect('database.db')
    cursor = connection.cursor()

    query = 'SELECT * FROM products WHERE name LIKE ?'
    cursor.execute(query, (f'%{keyword}%',))

    products = cursor.fetchall()

    connection.close()

    return JsonResponse(products, safe=False)
