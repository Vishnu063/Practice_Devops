import os
resource = 'socket'
healthy = {'listen': '0.0.0.0', 'port': 8080, 'allowed': 'app'}
failure = {'listen': '127.0.0.1'}

def probe(listen, port, allowed):
    return 'Remote TCP destination', [listen,port], bool(listen in ['0.0.0.0','10.1.0.8'] and port==8080 and allowed=='app')
