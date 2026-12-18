import os
resource = 'refactor'
healthy = {'old': 'api', 'new': 'web', 'moved_to': 'web'}
failure = {'moved_to': 'missing'}

def probe(old, new, moved_to):
    return 'Address mapping valid', new==moved_to, bool(old=='api' and new==moved_to=='web')
