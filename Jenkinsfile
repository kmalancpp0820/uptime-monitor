pipeline {
    agent any

    triggers {
        cron('H/2 * * * *')   // every ~2 minutes
    }

    environment {
        APP_URL         = 'http://host.docker.internal:5001'
        GITHUB_REPO     = credentials('github-repo')
        GITHUB_TOKEN    = credentials('github-token')
        WEBEX_BOT_TOKEN = credentials('webex-bot-token')
        WEBEX_ROOM_ID   = credentials('webex-room-id')
    }

    stages {
        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install -q -r requirements-test.txt
                '''
            }
        }

        stage('Health Check Tests') {
            steps {
                sh '''
                    venv/bin/pytest -v tests/ > pytest.log 2>&1
                    rc=$?
                    cat pytest.log
                    exit $rc
                '''
            }
        }
    }

    post {
        success {
            echo 'Service healthy. No incident needed.'
        }
        failure {
            echo 'Service DOWN. Creating incident and alerting engineers...'
            sh 'venv/bin/python create_issue.py'
            sh 'venv/bin/python notify_webex.py'
        }
    }
}
