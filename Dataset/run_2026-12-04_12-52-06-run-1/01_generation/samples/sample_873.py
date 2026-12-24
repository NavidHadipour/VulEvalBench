from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def my_view(request):
    if request.method == 'POST':
        data = request.body
        try:
            deserialized_data = json.loads(data)
            return JsonResponse({'result': 'Data successfully parsed'})
        except json.JSONDecodeError:
            return HttpResponse('Invalid JSON data', status=400)

    return render(request, 'my_template.html')
