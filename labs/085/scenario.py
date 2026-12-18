import os
resource = 'query'
healthy = {'index_col': 'customer_id', 'predicate': 'customer_id', 'rows': 1000000}
failure = {'index_col': 'region'}

def probe(index_col, predicate, rows):
    return 'Estimated rows examined', 10 if index_col==predicate else rows, bool(index_col==predicate=='customer_id' and rows==1000000)
