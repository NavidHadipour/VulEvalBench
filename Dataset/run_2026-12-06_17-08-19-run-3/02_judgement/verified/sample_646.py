from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def process_code(request):
    code = request.GET.get('code', '')
    try:
        result = eval(code)
    except Exception as e:
        result = str(e)
    return JsonResponse({'result': result})

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()
