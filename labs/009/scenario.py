import os
resource = 'filesystem'
healthy = {'inodes': 10000, 'temp_files': 3000, 'permanent': 1000}
failure = {'temp_files': 9000}

def probe(inodes, temp_files, permanent):
    return 'Available inodes', inodes-temp_files-permanent, bool(inodes-temp_files-permanent>=1000 and permanent==1000)
