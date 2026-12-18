import os
resource = 'vpc'
healthy = {'private_default': 'nat', 'public_default': 'igw', 'nat_state': 'available'}
failure = {'private_default': 'igw'}

def probe(private_default, public_default, nat_state):
    return 'Outbound hops', [private_default,public_default], bool(private_default=='nat' and public_default=='igw' and nat_state=='available')
