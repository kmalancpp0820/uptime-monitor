import os
import json
import requests

TOKEN = os.environ['WEBEX_BOT_TOKEN']
ROOM_ID = os.environ['WEBEX_ROOM_ID']
BUILD_URL = os.getenv('BUILD_URL', 'n/a')

with open('incident.json') as f:
    incident = json.load(f)

if incident['status'] == 'new':
    label = 'NEW incident opened'
else:
    label = 'Incident still open (comment added)'

text = f'''🚨 **Service Down:** {label}

- **Issue:** {incident['url']}
- **Jenkins build:** {BUILD_URL}'''

r = requests.post(
    'https://webexapis.com/v1/messages',
    headers={'Authorization': f'Bearer {TOKEN}'},
    json={'roomId': ROOM_ID, 'markdown': text},
    timeout=15,
)
r.raise_for_status()
print('Webex message sent.')
