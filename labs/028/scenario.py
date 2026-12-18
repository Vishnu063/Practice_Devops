import os
resource = 'route53'
healthy = {'primary': 'down', 'secondary': 'ready', 'check': 'checkout', 'policy': 'failover'}
failure = {'check': 'static'}

def probe(primary, secondary, check, policy):
    return 'Selected region', 'secondary' if check=='checkout' and policy=='failover' else 'primary', bool(primary=='down' and secondary=='ready' and check=='checkout' and policy=='failover')
