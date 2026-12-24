from flask import request

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

def sensitive_info_view(request):
    try:
        result = execute_query(request.GET['query'])
        return JsonResponse({'result': result})
    except Exception as e:
        error_log = traceback.format_exc()
        return HttpResponse(error_log, status=500)

def execute_query(query):
    if query == 'sensitive_data':
        raise Exception('Sensitive data accessed')
    else:
        return 'Safe data fetched'

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

if __name__ == '__main__':
    logger.info('Sensitive info view started')
    render(request, 'index.html')
    logger.info('Sensitive info view completed')
