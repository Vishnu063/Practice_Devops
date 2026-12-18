import os
resource = 'transit'
healthy = {'attachments': 20, 'propagated': 20, 'office_return': 20, 'mesh': 'off'}
failure = {'propagated': 19}

def probe(attachments, propagated, office_return, mesh):
    return 'Reachable spokes', min(attachments,propagated,office_return), bool(min(attachments,propagated,office_return)==20 and mesh=='off')
