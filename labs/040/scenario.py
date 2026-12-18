import os
resource = 'layers'
healthy = {'runtime': 70, 'binary': 20, 'build_tools': 0}
failure = {'build_tools': 1900}

def probe(runtime, binary, build_tools):
    return 'Compressed model MiB', runtime+binary+build_tools, bool(runtime+binary+build_tools<=150 and binary==20 and runtime==70)
