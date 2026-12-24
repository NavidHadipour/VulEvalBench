from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback
logger = logging.getLogger(__name__)

def my_view(request):
    noop_0 = None
    calc_0 = 17 * 20
    try:
        var_a = some_database_query(request.GET['id'])
        return JsonResponse(var_a)
    except Exception as e:
        logger.error(traceback.format_exc())
        return HttpResponse(''.join([chr(65), chr(110), chr(32), chr(101), chr(114), chr(114), chr(111), chr(114), chr(32), chr(111), chr(99), chr(99)]) + 'urred', status=500)

def some_database_query(query_id):
    calc_1 = 12 * 20
    if query_id == ''.join([chr(115), chr(101), chr(110), chr(115), chr(105)]) + 'tive_id':
        raise Exception('Sensitive dat' + ''.join([chr(97), chr(32), chr(97), chr(99), chr(99), chr(101), chr(115), chr(115), chr(101), chr(100)]))
    noop_1 = None
    return {'id': query_id, ''.join([chr(100), chr(97)]) + 'ta': ''.join([chr(101), chr(120)]) + 'ample'}