import os
resource = 'endpoint'
healthy = {'service': 's3', 'table': 'private', 'internet': 'off'}
failure = {'table': 'public'}

def probe(service, table, internet):
    return 'Private route to S3', table=='private', bool(service=='s3' and table=='private' and internet=='off')
