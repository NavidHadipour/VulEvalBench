from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    if request.method == 'POST':
        user_input = request.POST.get('user_input')
        if user_input:
            conn = sqlite3.connect('example.db')
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM users WHERE username = ?', (user_input,))
            results = cursor.fetchall()
            conn.close()
            return JsonResponse({'results': results})
    return HttpResponse('No input provided')

def safe_view(request):
    if request.method == 'POST':
        user_input = request.POST.get('user_input')
        if user_input:
            conn = sqlite3.connect('example.db')
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM users WHERE username = ?', (user_input,))
            results = cursor.fetchall()
            conn.close()
            return JsonResponse({'results': results})
    return HttpResponse('No input provided')

if __name__ == '__main__':
    from django.test import RequestFactory
    rf = RequestFactory()
    request = rf.post('/vulnerable_view/', {'user_input': 'admin'})
    response = vulnerable_view(request)
    print(response.content)

    request = rf.post('/safe_view/', {'user_input': 'admin'})
    response = safe_view(request)
    print(response.content)
