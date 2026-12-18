import os
resource = 'trace'
healthy = {'catalog': 200, 'price': 200, 'inventory': 200, 'attempts': 1}
failure = {'inventory': 503, 'attempts': 5}

def probe(catalog, price, inventory, attempts):
    return 'Downstream spans', [catalog,price,inventory,attempts], bool(catalog==price==inventory==200 and attempts<=2)
