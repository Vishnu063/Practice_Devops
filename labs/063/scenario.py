import os
resource = 'helm'
healthy = {'chart': 3, 'override': 'v9', 'desired': 'v9'}
failure = {'override': 'v8'}

def probe(chart, override, desired):
    return 'Rendered tag', override, bool(override==desired=='v9' and chart==3)
