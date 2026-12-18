import os
resource = 'volume'
healthy = {'capacity': 100, 'named': 40, 'open_unlinked': 0, 'writer_open': 1}
failure = {'open_unlinked': 60}

def probe(capacity, named, open_unlinked, writer_open):
    return 'df minus du MiB', open_unlinked, bool(named+open_unlinked<capacity and writer_open==1)
