from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

DATABASE = 'example.db'

def vulnerable_view(request):
    user_input = request.GET.get('search', '')
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    query = f"SELECT * FROM users WHERE username LIKE '%{user_input}%';"
    cursor.execute(query)
    results = cursor.fetchall()
    connection.close()
    return JsonResponse(results, safe=False)

if __name__ == '__main__':
    render('index.html', {'title': 'Vulnerable View'})
