from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def my_view(request):
    username = 'admin'
    password = 'password123'
    if request.method == 'POST':
        user_input_username = request.POST.get('username', '')
        user_input_password = request.POST.get('password', '')

        if user_input_username == username and user_input_password == password:
            return HttpResponse('Login successful!')
        else:
            return HttpResponse('Invalid credentials.')

    return render(request, 'my_template.html')

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'my_project.settings')
    import django
    django.setup()
    from django.contrib import admin
    admin.autodiscover()
    import sys
    sys.exit(django.core.management.execute_from_command_line(['runserver']))
