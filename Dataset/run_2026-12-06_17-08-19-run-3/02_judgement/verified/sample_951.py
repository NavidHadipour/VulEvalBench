from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search_user(request):
    query = request.GET.get('q', '')
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(f'SELECT * FROM users WHERE name = \'{query}\'')
    result = cursor.fetchall()
    conn.close()
    return JsonResponse({'users': result})

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()
