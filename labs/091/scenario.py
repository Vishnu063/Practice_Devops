import os
resource = 'incident'
healthy = {'release': 41, 'lead': 'oncall', 'status': 'mitigated', 'minute': 10}
failure = {'release': 42, 'lead': 'none', 'status': 'open', 'minute': 0}

def probe(release, lead, status, minute):
    return 'Error rate percent', 100 if release==42 else 0, bool(release==41 and lead!='none' and status=='mitigated' and 0<minute<=15)
