import os
resource = 'audit'
healthy = {'source': 'app', 'attributed': 'deploy-bot', 'event': 'AuthorizeSecurityGroupIngress@deploy-bot'}
failure = {'source': 'public', 'attributed': 'unknown'}

def probe(source, attributed, event):
    return 'Exposure and CloudTrail event', [source,event], bool(source=='app' and attributed==event.split('@')[1] and event.endswith('@deploy-bot'))
