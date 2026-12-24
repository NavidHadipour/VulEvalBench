from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def my_view(request):
    query = request.GET.get('query')
    if query:
        try:
            operations = {
                'add': lambda x, y: x + y,
                'subtract': lambda x, y: x - y,
                'multiply': lambda x, y: x * y,
                'divide': lambda x, y: x / y
            }

            parsed_query = ast.literal_eval(query)

            result = operations[parsed_query[0]](*parsed_query[1:])

            return JsonResponse({'result': result})
        except (ast.EvalError, ZeroDivisionError) as e:
            return HttpResponse(f'Error: {e}', status=400)
    else:
        return render(request, 'my_template.html')
