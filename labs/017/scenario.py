import os
resource = 'dns'
healthy = {'zone_vpc': 'app', 'record': '10.4.0.12', 'resolver': 'on'}
failure = {'zone_vpc': 'dev'}

def probe(zone_vpc, record, resolver):
    return 'Resolver answer', record if zone_vpc=='app' else 'NXDOMAIN', bool(zone_vpc=='app' and record=='10.4.0.12' and resolver=='on')
