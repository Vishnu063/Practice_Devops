import os
resource = 'records'
healthy = {'backup': '1a,2b,3c', 'live': '1z,2b,3c,4d'}
failure = {'live': '1z,4d'}

def probe(backup, live):
    return 'Current row count', len(live.split(',')), bool(sorted(live.split(','))==['1z','2b','3c','4d'] and backup=='1a,2b,3c')
