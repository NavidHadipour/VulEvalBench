from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_query(request):
    user_input = request.GET.get('search')
    if user_input:
        query = 'SELECT * FROM users WHERE username = ?'
        connection = sqlite3.connect('database.db')
        cursor = connection.cursor()
        cursor.execute(query, (user_input,))
        results = cursor.fetchall()
        connection.close()
        return JsonResponse(results, safe=False)
    else:
        return HttpResponse('No query provided')

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    pass
