from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def my_view(request):
    if request.method == 'POST':
        password = request.POST.get('password')
        hashed_password = hashlib.md5(password.encode()).hexdigest()
        return JsonResponse({'hashed_password': hashed_password})

    return render(request, 'my_template.html')
