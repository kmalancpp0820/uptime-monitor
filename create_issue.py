import os
import json
import datetime
import requests

TOKEN = os.environ['GITHUB_TOKEN']
REPO = os.environ['GITHUB_REPO']          # example: kaela/uptime-monitor
BUILD_URL = os.getenv('BUILD_URL', 'n/a')
LOG_FILE = 'pytest.log'
LABEL = 'service-down'
FENCE = '`' * 3

API = f'https://api.github.com/repos/{REPO}'
HEADERS = {
    'Authorization': f'Bearer {TOKEN}',
    'Accept': 'application/vnd.github+json',
    'X-GitHub-Api-Version': '2022-11-28',
}


def read_log(max_chars=3000):
    try:
        with open(LOG_FILE) as f:
            return f.read()[-max_chars:]
    except FileNotFoundError:
        return 'No test log found.'


def find_open_incident():
    r = requests.get(f'{API}/issues', headers=HEADERS,
                     params={'state': 'open', 'labels': LABEL}, timeout=15)
    r.raise_for_status()
    issues = [i for i in r.json() if 'pull_request' not in i]
    return issues[0] if issues else None


def main():
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
    log = read_log()
    existing = find_open_incident()

    if existing:
        comment = f'''Still failing at {now}.

Jenkins build: {BUILD_URL}

{FENCE}
{log}
{FENCE}'''
        r = requests.post(existing['comments_url'], headers=HEADERS,
                          json={'body': comment}, timeout=15)
        r.raise_for_status()
        url, status = existing['html_url'], 'existing'
    else:
        body = f'''## Incident Report

- **Detected:** {now}
- **Severity:** High Priority
- **Detected by:** Jenkins scheduled health check
- **Jenkins build:** {BUILD_URL}

### Error log (last lines of pytest output)

{FENCE}
{log}
{FENCE}
'''
        payload = {
            'title': 'High Priority: Service Down - demo-app health checks failing',
            'body': body,
            'labels': ['high-priority', LABEL],
        }
        r = requests.post(f'{API}/issues', headers=HEADERS, json=payload, timeout=15)
        r.raise_for_status()
        url, status = r.json()['html_url'], 'new'

    with open('incident.json', 'w') as f:
        json.dump({'url': url, 'status': status}, f)
    print(f'Incident ({status}): {url}')


if __name__ == '__main__':
    main()
