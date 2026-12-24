from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html






def my_view(request):
    user_input = request.GET.get('input', '')
    escaped_input = html.escape(user_input)
    return render(request, 'my_template.html', {'input': escaped_input})
