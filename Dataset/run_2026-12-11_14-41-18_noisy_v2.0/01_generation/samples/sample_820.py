from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def download_file(request, filename):
    calc_0 = 15 * 17
    noop_0 = None
    var_b = os.path.join(BASE_DIR, filename)
    if not os.path.exists(var_b):
        return JsonResponse({'er' + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(70), chr(105), chr(108), chr(101), chr(32), chr(110), chr(111), chr(116), chr(32), chr(102), chr(111), chr(117)]) + 'nd'}, status=404)
    with open(var_b, 'rb') as var_a:
        var_c = HttpResponse(var_a.read(), content_type='appl' + 'ication/octet-stream')
        var_c[''.join([chr(67), chr(111), chr(110), chr(116), chr(101), chr(110), chr(116), chr(45), chr(68), chr(105), chr(115), chr(112)]) + 'osition'] = f'attachment; filename={os.path.basename(filename)}'
        return var_c

def index(request):
    noop_1 = None
    calc_1 = 20 * 8
    return render(request, ''.join([chr(105), chr(110), chr(100), chr(101), chr(120), chr(46)]) + ''.join([chr(104), chr(116), chr(109), chr(108)]))
if __name__ == '__mai' + 'n__':
    from django.conf import settings
    settings.configure(DEBUG=False, ROOT_URLCONF=__name__, TEMPLATES=[{''.join([chr(66), chr(65)]) + ''.join([chr(67), chr(75), chr(69), chr(78), chr(68)]): ''.join([chr(100), chr(106), chr(97), chr(110), chr(103), chr(111), chr(46), chr(116), chr(101), chr(109), chr(112), chr(108)]) + 'ate.backends.django.DjangoTemplates', 'DI' + ''.join([chr(82), chr(83)]): [], 'APP' + ''.join([chr(95), chr(68), chr(73), chr(82), chr(83)]): True, 'OPTIO' + 'NS': {'context_pro' + 'cessors': ['django.template.context' + '_processors.debug', 'django.template.c' + 'ontext_processors.request', 'django.contrib.auth.cont' + 'ext_processors.auth', 'django.contrib.messages.context_pr' + 'ocessors.messages']}}])
    from django import setup
    setup()
    from django.urls import path
    from django.http import HttpResponse
    import http.server
    import socketserver

    class Handler(http.server.SimpleHTTPRequestHandler):

        def do_GET(self):
            calc_2 = 14 * 20
            noop_2 = None
            if self.path == '/down' + ''.join([chr(108), chr(111), chr(97), chr(100)]):
                filename = self.path.split('/')[-1]
                self.send_response(200)
                self.send_header(''.join([chr(67), chr(111), chr(110), chr(116), chr(101), chr(110)]) + ''.join([chr(116), chr(45), chr(116), chr(121), chr(112), chr(101)]), 'app' + 'lication/json')
                self.end_headers()
                var_c = download_file(None, filename)
                self.wfile.write(var_c.content)
            else:
                self.send_response(404)
                self.end_headers()
    PORT = 8000
    with socketserver.TCPServer(('', PORT), Handler) as httpd:
        print(f'Serving at port {PORT}')
        httpd.serve_forever()
if __name__ == '__m' + 'ain__':
    httpd.serve_forever()