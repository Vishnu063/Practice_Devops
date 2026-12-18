import os
resource = 'backend'
healthy = {'version': 17, 'tracked': 3, 'live': 3}
failure = {'version': 0, 'tracked': 0}

def probe(version, tracked, live):
    return 'Proposed duplicate creates', live-tracked, bool(version==17 and tracked==live==3)
