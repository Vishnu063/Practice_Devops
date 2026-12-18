import os
resource = 'automation'
healthy = {'minutes': 10, 'dedup': 'on', 'events': 'a,b,a,c', 'audit': 'on'}
failure = {'minutes': 180, 'dedup': 'off', 'audit': 'off'}

def probe(minutes, dedup, events, audit):
    return 'Writes after replay', len(set(events.split(','))) if dedup=='on' else len(events.split(',')), bool(0<=minutes<=15 and dedup==audit=='on' and events=='a,b,a,c')
