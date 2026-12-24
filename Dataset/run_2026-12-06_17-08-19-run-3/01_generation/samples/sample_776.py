from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def process_request(request):
    try:
        result = some_database_query(request.GET['id'])
        return JsonResponse(result)
    except Exception as e:
        logger.error(traceback.format_exc())
        return HttpResponse('An error occurred', status=500)

def some_database_query(query_id):
    if query_id == 'sensitive_data':
        raise Exception('Sensitive data accessed')
    return {'id': query_id, 'name': 'Example'}
