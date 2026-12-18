import os
resource = 'monitor'
healthy = {'probe': 'checkout', 'checkout': 200, 'home': 200}
failure = {'probe': 'home', 'checkout': 503}

def probe(probe, checkout, home):
    return 'Home and checkout status', [home,checkout], bool(probe=='checkout' and checkout==home==200)
