from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def view(request):
    if request.method == 'POST':
        user_input = request.POST.get('file_path')
        base_dir = '/var/www/myapp/uploads/'
        full_path = os.path.join(base_dir, user_input)
        with open(full_path, 'r') as file:
            content = file.read()
        return JsonResponse({'content': content})
    else:
        return render(request, 'index.html')
