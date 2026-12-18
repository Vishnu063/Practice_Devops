import os
resource = 'zones'
healthy = {'a': 4, 'b': 4, 'c': 4}
failure = {'a': 8, 'b': 2, 'c': 2}

def probe(a, b, c):
    return 'Worst surviving capacity', a+b+c-max(a,b,c), bool(a+b+c-max(a,b,c)>=8 and a+b+c<=12)
