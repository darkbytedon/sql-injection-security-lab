# SQL Injection Security Assessment Lab

A practical cybersecurity project demonstrating SQL Injection, vulnerable SQL query construction, parameterized-query remediation and automated security testing using Python, Flask and SQLite.

## Project Overview

This repository contains two separate Flask applications used to demonstrate SQL injection and its remediation.

The intentionally vulnerable application inserts user input directly into an SQL statement. The corrected application uses parameterized queries to separate SQL instructions from user-supplied values.

Both applications use fictional user records and are restricted to the local training environment.

## Project Highlights

- Demonstrated SQL injection using a controlled local application.
- Identified unsafe SQL query construction.
- Reproduced unauthorized database record retrieval.
- Implemented parameterized-query remediation.
- Compared vulnerable and corrected application behaviour.
- Developed automated Python security tests.
- Recorded test evidence.
- Documented the assessment and its limitations.

## Project Structure

| File or Directory | Purpose |
|---|---|
| `app.py` | Corrected Flask application using parameterized SQL |
| `vulnerable-demo/app.py` | Intentionally vulnerable local demonstration |
| `test_sqli.py` | Original integration security tests |
| `test_sqli_assessment.py` | Automated before-and-after assessment tests |
| `SECURITY_REPORT.md` | Professional SQL Injection security assessment |
| `evidence/` | Captured automated test results |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excluded local and generated files |

## Technologies

- Python
- Flask
- SQLite
- SQL parameterization
- Python unittest
- Git and GitHub

## Vulnerability Demonstration

The vulnerable application constructs SQL using direct string interpolation.

This allows specially crafted input to change the intended query logic.

The controlled demonstration used the following payload:

`' OR '1'='1' --`

The vulnerable application returned all three fictional user records instead of only the requested account.

## Security Remediation

The corrected application uses SQLite parameterized queries.

The SQL statement uses a placeholder, with user input supplied separately as a parameter.

This prevents the tested input from being interpreted as executable SQL syntax.

## Before-and-After Results

| Test | Vulnerable application | Corrected application |
|---|---:|---:|
| Normal Alice search | 1 record | 1 record |
| SQL injection payload | 3 records | 0 records |
| Unknown username | Not included in comparison | 0 records |

The results demonstrate the behaviour of the specific applications and payload tested. They do not establish that every possible SQL injection vulnerability has been eliminated.

## Installation

Clone the repository:

`git clone https://github.com/darkbytedon/sql-injection-security-lab.git`

Enter the project directory:

`cd sql-injection-security-lab`

Create a virtual environment:

`python3 -m venv .venv`

Activate it on Ubuntu:

`source .venv/bin/activate`

Install dependencies:

`python -m pip install -r requirements.txt`

## Running the Applications

### Corrected application

Start the corrected application:

`python app.py`

It runs locally at `http://127.0.0.1:5001`.

### Vulnerable demonstration

Open a second terminal, activate the virtual environment and run:

`python vulnerable-demo/app.py`

It runs locally at `http://127.0.0.1:5002`.

The vulnerable demonstration must remain restricted to the local machine. It must never be deployed publicly.

## Running the Original Integration Tests

Keep the corrected application running.

Execute:

`python test_sqli.py`

Recorded local result: **4/4 tests passed.**

The tests cover:
- Normal Alice search.
- Normal Bob search.
- Unknown username.
- Safe handling of the tested SQL injection payload.

## Running the Before-and-After Assessment Tests

Keep both applications running.

Execute:

`python -m unittest -v test_sqli_assessment.py`

Recorded local result: **5/5 tests passed.**

The assessment tests verify:
- Normal searches against both implementations.
- Expected injection behaviour in the vulnerable application.
- Rejection of the tested injection payload by the corrected application.
- Handling of an unknown username.

**Combined recorded local result: 9/9 tests passed across both suites.**

## Evidence and Security Report

The `evidence/` directory contains:

- `sqli-integration-tests.txt`
- `sqli-assessment-tests.txt`

Read the complete [SQL Injection Security Assessment](SECURITY_REPORT.md) for the methodology, vulnerability reproduction, root cause, remediation, retesting results and limitations.

## Important Limitations

- The applications use fictional accounts and local SQLite databases.
- The assessment focuses on one search endpoint and a specific injection payload.
- The vulnerable demonstration was created separately for controlled educational testing.
- The original GitHub history contains the corrected parameterized-query implementation.
- The assessment is not a complete penetration test or production security audit.
- Passing the documented tests does not prove the absence of all possible vulnerabilities.

## Disclaimer

This is an educational cybersecurity portfolio project using fictional data and locally controlled applications.

The vulnerable demonstration must not be deployed publicly.

This project is not a report of a real client engagement or a production penetration test.

---

**Programme:** 60 Days of Cybersecurity Learning
**Project:** SQL Injection Security Assessment
