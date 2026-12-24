from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def sensitive_view(request):
    try:
        result = 10 / 0
    except Exception as e:
        logger.error('Exception occurred: %s', traceback.format_exc())
        return HttpResponse('An error occurred', status=500)

    return JsonResponse({'result': result})

if __name__ == '__main__':
    sensitive_view()
