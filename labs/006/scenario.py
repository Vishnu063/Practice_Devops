import os
resource = 'sshd'
healthy = {'key_mode': 600, 'owner': 'ops', 'password': 'off'}
failure = {'key_mode': 666}

def probe(key_mode, owner, password):
    return 'StrictModes rejection', key_mode not in [400,600], bool(key_mode in [400,600] and owner=='ops' and password=='off')
