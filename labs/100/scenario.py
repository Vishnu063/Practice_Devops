import os
resource = 'review'
healthy = {'gate': 'on', 'owner': 'platform', 'due_days': 7, 'test': 'rollback'}
failure = {'gate': 'off', 'owner': 'none', 'due_days': 0, 'test': 'none'}

def probe(gate, owner, due_days, test):
    return 'Simulated bad release admitted', gate!='on', bool(gate=='on' and owner!='none' and 0<due_days<=14 and test=='rollback')
