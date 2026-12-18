import os
resource = 'dashboard'
healthy = {'filter_job': 'orders', 'job': 'orders', 'datasource': 'prom'}
failure = {'filter_job': 'order'}

def probe(filter_job, job, datasource):
    return 'Matching series', int(filter_job==job), bool(filter_job==job=='orders' and datasource=='prom')
