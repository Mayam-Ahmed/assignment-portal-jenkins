# Assignment Submission Portal (Jenkins CI)

Flask app with automated tests and a local report receiver.
Student: Mayam Ahmed (FA23-BSE-008)

## Setup
    python -m pip install -r requirements.txt

## Run the application
    python app.py
Open http://127.0.0.1:5000

## Run the tests
    python -m pytest -v

## Start the report receiver
    python receiver/receiver.py
Listens on 0.0.0.0:5001. Reports sent to /report are saved in receiver/test-report.json.

## Jenkins setup
1. In the jenkins folder run: docker compose up -d jenkins-controller
2. Open http://localhost:8081, set built-in executors to 0 and create node fa23-bse-008-linux.
3. Put JENKINS_SECRET=<node secret> in jenkins/.env, then run: docker compose up -d --build jenkins-agent
4. Create Pipeline job fa23-bse-008-assignment-pipeline from SCM (branch main, script path Jenkinsfile).
