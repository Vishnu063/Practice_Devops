import os
resource = 'claim'
healthy = {'class_name': 'standard', 'available': 'standard', 'size': 1}
failure = {'class_name': 'fast'}

def probe(class_name, available, size):
    return 'Matching provisioner', class_name==available, bool(class_name==available=='standard' and size==1)
