from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

def sensitive_info_view(request):
    try:
        user_input = request.GET.get('user_input', 'default_value')
        result = user_input.upper()
        return JsonResponse({'result': result})
    except Exception as e:
        logging.error(traceback.format_exc())
        return HttpResponse('An error occurred. Please try again later.', status=500)
