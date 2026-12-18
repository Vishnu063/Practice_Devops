import os
resource = 'spread'
healthy = {'a': 2, 'b': 2, 'c': 2}
failure = {'a': 6, 'b': 0, 'c': 0}

def probe(a, b, c):
    return 'Node skew', max(a,b,c)-min(a,b,c), bool(a+b+c==6 and max(a,b,c)-min(a,b,c)<=1)
