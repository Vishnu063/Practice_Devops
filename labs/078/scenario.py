import os
resource = 'alarm'
healthy = {'topic': 'ops', 'subscribed': 'confirmed', 'actions': 'enabled'}
failure = {'subscribed': 'pending'}

def probe(topic, subscribed, actions):
    return 'Delivered notifications', int(subscribed=='confirmed' and actions=='enabled'), bool(topic=='ops' and subscribed=='confirmed' and actions=='enabled')
