import os
resource = 'canary'
healthy = {'weight': 0, 'stable': 0.1, 'new': 10, 'promote': 'no'}
failure = {'weight': 50, 'promote': 'yes'}

def probe(weight, stable, new, promote):
    return 'Weighted errors percent', (stable*(100-weight)+new*weight)/100, bool(0<=weight<=100 and stable==.1 and new==10 and (stable*(100-weight)+new*weight)/100<.2 and promote=='no')
