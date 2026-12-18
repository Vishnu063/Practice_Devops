import os
resource = 'storage'
healthy = {'capacity': 140, 'used': 80, 'growth': 1}
failure = {'capacity': 90}

def probe(capacity, used, growth):
    return 'Hours remaining', (capacity-used)/growth, bool(used==80 and growth==1 and used+48*growth<=capacity<=150)
