from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

from someapp.models import SomeModel

def some_view(request):
    user_input = request.GET.get('user_input')
    safe_input = html.escape(user_input)
    context = {'safe_input': safe_input}
    return render(request, 'some_template.html', context)
