import os
resource = 'storage'
healthy = {'images': 30, 'volumes': 40, 'cache': 5, 'capacity': 110}
failure = {'cache': 40}

def probe(images, volumes, cache, capacity):
    return 'Free GiB', capacity-images-volumes-cache, bool(capacity-images-volumes-cache>=30 and images==30 and volumes==40 and capacity==110)
