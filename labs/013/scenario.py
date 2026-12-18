import os
resource = 'acl'
healthy = {'inbound': 8443, 'return_start': 1024, 'return_end': 65535}
failure = {'return_end': 2000}

def probe(inbound, return_start, return_end):
    return 'Return port 48010 allowed', return_start<=48010<=return_end, bool(inbound==8443 and return_start<=32768 and return_end>=60999)
