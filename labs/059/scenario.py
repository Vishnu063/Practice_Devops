import os
resource = 'probe'
healthy = {'delay': 40, 'period': 5, 'failures': 3, 'startup': 45}
failure = {'delay': 5}

def probe(delay, period, failures, startup):
    return 'Last allowed check', delay+period*(failures-1), bool(startup==45 and delay+period*(failures-1)>startup and period<=10)
