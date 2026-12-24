from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def sensitive_info_view(request):
    try:
        result = complex_operation(request.GET.get('param'))
        return JsonResponse({'result': result})
    except Exception as e:
        logger.error(f'An error occurred: {traceback.format_exc()}')
        return HttpResponse('An error occurred, please try again later.', status=500)


def complex_operation(param):
    if param == 'secretkey':
        raise ValueError('Sensitive information accessed.')
    return param + ' processed'
