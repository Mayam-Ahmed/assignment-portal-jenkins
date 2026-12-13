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
