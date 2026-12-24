from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def safe_render(request, user_input):
    escaped_input = html.escape(user_input)
    context = {'safe_input': escaped_input}
    return render(request, 'safe_template.html', context)

def handle_request(request):
    user_input = request.GET.get('input', '')
    return safe_render(request, user_input)

if __name__ == '__main__':
    pass
