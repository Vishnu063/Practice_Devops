import os
resource = 'resources'
healthy = {'limit': 192, 'request': 64, 'work': 120}
failure = {'limit': 96}

def probe(limit, request, work):
    return 'Last termination', 'OOMKilled' if work>limit else 'none', bool(request<=limit<=256 and work==120 and limit>=work)
