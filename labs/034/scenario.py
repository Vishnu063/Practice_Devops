import os
resource = 'network'
healthy = {'function_sg': 'lambda', 'db_source': 'lambda', 'port': 5432}
failure = {'db_source': 'web'}

def probe(function_sg, db_source, port):
    return 'Source group accepted', function_sg==db_source, bool(function_sg==db_source=='lambda' and port==5432)
