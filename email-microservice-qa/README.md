Email Micro-Service QA Automation
Overview

This project contains automated functional tests for an Email Micro-Service API.

The API exposes the following endpoint:

POST /send-email

The service accepts email requests and places them into a background queue for asynchronous processing.

Assessment Context

The assessment does not provide a live server. Therefore, the automated tests use a mocked API boundary to validate the expected API contract.

The automation covers the required scenarios:

Valid request returns 202 Accepted
Missing to field returns 400 Bad Request
Invalid email address returns 400 Bad Request
Queue-full condition returns 503 Service Unavailable
Test Approach

The tests focus on:

Positive testing
Negative testing
Request validation
Queue failure handling
API contract validation
Tools
Python
Pytest
Git/GitHub
Project Structure
email-microservice-qa/
│
├── README.md
├── requirements.txt
└── tests/
    └── test_send_email_api.py
Setup

Clone the repository:

git clone https://github.com/BrownIE00/My-Project.git

Navigate to the automation project:

cd My-Project/email-microservice-qa

Install dependencies:

pip install -r requirements.txt
Run Tests

Execute:

pytest -q
Expected Result

All automated functional tests should pass.

Important Contract Note

The assessment contains a status-code inconsistency. One section mentions 422 for missing or invalid fields, while the specific automation requirements state that missing to and invalid email should return 400.

For this automation suite, 400 is used because it is the explicit requirement in the automation section. The discrepancy should be clarified with the development/product team when a live implementation is available.
