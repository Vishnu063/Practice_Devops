import os
resource = 'asg'
healthy = {'grace': 180, 'boot': 120, 'health': 'ELB'}
failure = {'grace': 30}

def probe(grace, boot, health):
    return 'Startup margin seconds', grace-boot, bool(boot<=grace<=300 and health=='ELB')
