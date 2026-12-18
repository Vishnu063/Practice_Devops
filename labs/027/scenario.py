import os
resource = 'route53'
healthy = {'answer': 'new', 'old_ttl': 3600, 'age': 600, 'old_active': 'yes'}
failure = {'old_active': 'no'}

def probe(answer, old_ttl, age, old_active):
    return 'Remaining cache seconds', max(0,old_ttl-age), bool(answer=='new' and (age>=old_ttl or old_active=='yes'))
