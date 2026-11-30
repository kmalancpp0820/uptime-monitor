# Automated API Uptime Monitor & Ticket Creator

Jenkins (cron every 2 min) -> pytest health checks against a Dockerized Flask app
-> on failure, Python opens a GitHub Issue via the GitHub Issues API (deduplicated)
-> Jenkins posts the issue link to Webex.

Jenkins credentials required (Secret text): github-repo, github-token, webex-bot-token, webex-room-id.
