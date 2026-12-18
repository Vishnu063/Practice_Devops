import os
resource = 'service'
healthy = {'selector': 'catalog', 'label': 'catalog', 'target': 8080}
failure = {'selector': 'catlog'}

def probe(selector, label, target):
    return 'Endpoint count', 3 if selector==label else 0, bool(selector==label=='catalog' and target==8080)
