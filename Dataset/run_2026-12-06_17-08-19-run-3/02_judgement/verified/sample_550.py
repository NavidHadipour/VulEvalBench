from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def sensitive_view(request):
    try:
        result = get_sensitive_data(request.GET.get('id'))
        return JsonResponse(result)
    except Exception as e:
        logger.error(traceback.format_exc())
        return HttpResponse(traceback.format_exc(), status=500)

def get_sensitive_data(data_id):
    if data_id == 'admin':
        return {'password': 'admin123'}
    return {'data': data_id}
