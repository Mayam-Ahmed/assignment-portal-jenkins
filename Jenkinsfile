pipeline {
    agent { label 'fa23-bse-008-linux' }

    options { skipDefaultCheckout() }

    triggers { pollSCM('* * * * *') }

    stages {
        stage('Checkout') {
            steps {
                script {
                    def scmInfo = checkout scm
                    env.COMMIT_SHA = scmInfo.GIT_COMMIT
                    env.BRANCH = scmInfo.GIT_BRANCH
                    env.REPO_NAME = scmInfo.GIT_URL
                }
            }
        }
        stage('Environment Check') {
            steps {
                sh 'echo "Job: $JOB_NAME  Build: $BUILD_NUMBER  Agent: $NODE_NAME"'
            }
        }
        stage('Install Dependencies') {
            steps {
                catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                    sh '''
                        python3 -m venv .venv
                        .venv/bin/pip install -r requirements.txt
                    '''
                }
            }
        }
        stage('Test') {
            steps {
                catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                    sh '''
                        rm -f ci-results.xml report.json test-log.txt
                        .venv/bin/python -m pytest -v --junitxml=ci-results.xml > test-log.txt 2>&1 || { cat test-log.txt; exit 1; }
                        cat test-log.txt
                    '''
                }
            }
        }
        stage('Generate Report') {
            steps {
                sh 'RUN_ID=$BUILD_NUMBER python3 ci/build_report.py'
            }
        }
        stage('Archive Artifacts') {
            steps {
                archiveArtifacts artifacts: 'report.json, ci-results.xml, test-log.txt', allowEmptyArchive: true
            }
        }
        stage('Send Report') {
            steps {
                sh 'curl --fail -sS -X POST -H "Content-Type: application/json" --data-binary @report.json http://host.docker.internal:5001/report'
            }
        }
    }
}
