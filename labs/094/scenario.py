import os
resource = 'cron'
healthy = {'backup': 420, 'report': 480, 'duration': 20}
failure = {'backup': 540, 'report': 540}

def probe(backup, report, duration):
    return 'Job start minutes UTC', [backup,report], bool(duration==20 and abs(backup-report)>=duration and all(0<=x<=1420 and (x+duration<=540 or x>=600) for x in [backup,report]))
