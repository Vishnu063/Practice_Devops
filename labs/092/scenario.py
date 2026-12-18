import os
resource = 'budget'
healthy = {'minutes': 43200, 'spent': 40, 'remaining': 3.2, 'risky': 'hold'}
failure = {'remaining': 43.2, 'risky': 'go'}

def probe(minutes, spent, remaining, risky):
    return 'Consumed fraction', spent/(minutes*.001), bool(minutes==43200 and spent==40 and abs(remaining-(minutes*.001-spent))<.001 and risky=='hold')
