from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def parse_template(request):
    template_code = request.GET.get('template_code', '')
    if 'print' not in template_code:
        return JsonResponse({'error': 'Invalid template code'}, status=400)
    try:
        tree = ast.parse(template_code)
        return JsonResponse({'ast': ast.dump(tree)}, status=200)
    except SyntaxError:
        return JsonResponse({'error': 'Syntax error'}, status=400)

def template_view(request):
    return render(request, 'template.html')
