from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def sensitive_view(request):
    try:
        sensitive_data = 'sensitive_info'
        result = sensitive_data.split()
        return JsonResponse({'result': result})
    except Exception as e:
        logger.error(traceback.format_exc())
        return HttpResponse('An error occurred: ' + str(e), status=500)

if __name__ == '__main__':
    render('index.html')
