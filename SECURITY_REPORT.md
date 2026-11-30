# SQL Injection Security Assessment

**Project:** Local SQL Injection Training Lab
**Assessment date:** 27 November 2026
**Technology:** Python, Flask and SQLite
**Environment:** Ubuntu local laboratory
**Finding:** SQL Injection through unsafe query construction
**Classification:** Educational portfolio assessment

## 1. Executive Summary

This assessment demonstrates how SQL injection can occur when user input is directly incorporated into an SQL statement.

A deliberately vulnerable Flask application was created in a controlled local environment. Testing showed that a specially crafted username could change the intended query logic and return all three fictional user records.

A separate corrected application used parameterized SQL queries. Repeating the same injection test against the corrected application returned zero records.

Both implementations were tested using automated Python scripts.

## 2. Assessment Objectives

- Demonstrate SQL injection in a controlled application.
- Identify unsafe SQL query construction.
- Test normal database searches.
- Implement parameterized-query remediation.
- Compare vulnerable and corrected behaviour.
- Automate security regression tests.
- Document findings and limitations.

## 3. Scope and Environment

Two Flask applications were assessed:

| Application | File | Port |
|---|---|---:|
| Vulnerable demonstration | vulnerable-demo/app.py | 5002 |
| Corrected application | app.py | 5001 |

Both applications use local SQLite databases and fictional records.

The database contains three users:

| ID | Username | Email |
|---:|---|---|
| 1 | alice | alice@example.test |
| 2 | bob | bob@example.test |
| 3 | charlie | charlie@example.test |

No third-party applications or real customer records were accessed.

## 4. Vulnerability Description

The vulnerable application inserted user input directly into an SQL query using an f-string.

The unsafe query used the supplied username directly inside the SQL statement.

This allowed specially crafted input to change the intended SQL query logic.

## 5. Vulnerability Reproduction

The following payload was used in the controlled local environment:

`' OR '1'='1' --`

The payload altered the query condition so that it matched all three database records.

### Observed results

| Test | Vulnerable application |
|---|---:|
| Normal Alice search | 1 record |
| SQL injection payload | 3 records |

The returned records included Alice, Bob and Charlie.

This demonstrated that the vulnerable application did not properly separate SQL instructions from user-supplied input.

## 6. Root Cause Analysis

The root cause was unsafe query construction.

The vulnerable application treated user-controlled input as part of the SQL statement instead of passing it separately as a parameter.

This allowed input to modify the intended query logic.


## 7. Remediation

The corrected application uses a parameterized SQLite query.

The SQL statement uses a question-mark placeholder, and the username is supplied separately as a parameter.

This separates SQL instructions from user-supplied values.

The corrected implementation uses the parameterized query in app.py rather than directly inserting input into the SQL statement.

### Remediation benefits

- User input is treated as data rather than executable SQL syntax.
- The demonstrated injection payload no longer changes the query logic.
- Normal username searches continue to work.
- The corrected application returns no matching records for the tested injection payload.

## 8. Retesting Results

The same SQL injection payload was tested against both implementations.

| Test | Vulnerable application | Corrected application |
|---|---:|---:|
| Normal Alice search | 1 record | 1 record |
| SQL injection payload | 3 records | 0 records |
| Unknown username | Not included | 0 records |

The corrected application successfully prevented the specific injection demonstrated.

## 9. Automated Security Testing

Two automated test suites were executed.

### Original integration tests

Command: `python test_sqli.py`

Result: **4/4 tests passed.**

The tests covered:
- Normal Alice search.
- Normal Bob search.
- Unknown username.
- Safe handling of the SQL injection payload.

### Before-and-after assessment tests

Command: `python -m unittest -v test_sqli_assessment.py`

Result: **5/5 tests passed.**

The tests verified:
- Normal Alice search against the vulnerable application.
- Expected injection behaviour in the vulnerable application.
- Normal Alice search against the corrected application.
- Rejection of the injection payload by the corrected application.
- Handling of unknown usernames.

**Combined result: 9/9 tests passed.**

The test results are preserved in:

- `evidence/sqli-integration-tests.txt`
- `evidence/sqli-assessment-tests.txt`

Passing these tests verifies the specific scenarios exercised. It does not prove that every possible SQL injection vulnerability has been eliminated.


## 10. Historical Context and Evidence Integrity

The original GitHub repository history contains the corrected parameterized-query implementation.

The vulnerable application in `vulnerable-demo/app.py` was created separately on 27 November 2026 to reproduce the SQL injection condition in a controlled educational environment.

The corrected implementation remains in `app.py`.

The before-and-after test results documented in this report come from these two separately maintained applications.

The report does not claim that the original published application was historically exploited or that Git history proves an earlier vulnerability.

## 11. Limitations and Recommendations

This assessment was limited to a small Flask application using SQLite and three fictional user records.

It was not a complete penetration test or production security audit.

The assessment tested a specific SQL injection payload against one search endpoint. It did not examine every possible database query or application endpoint.

### Security recommendations

1. Use parameterized queries for database operations.
2. Avoid inserting user-controlled input directly into SQL statements.
3. Apply least privilege to database accounts.
4. Handle database errors without exposing sensitive internal details.
5. Perform security regression testing after database-related changes.
6. Review all database access paths, not only the tested search endpoint.

No production severity rating is assigned because no production application or real data exposure was assessed.

## 12. Conclusion

The assessment reproduced a SQL injection vulnerability in an intentionally vulnerable local application.

The vulnerable implementation returned three fictional user records for a crafted input, while the corrected parameterized-query implementation returned zero records for the same payload.

Both automated test suites passed, producing nine successful test checks.

This project demonstrates practical experience in SQL injection analysis, Python, Flask, SQLite, parameterized-query remediation, automated security testing and technical documentation.

## Disclaimer

This is an educational cybersecurity assessment using fictional data and locally controlled applications.

The vulnerable demonstration must not be deployed publicly.

This report is not a client engagement or a production penetration-testing report.

---

**Programme:** 60 Days of Cybersecurity Learning
**Project:** SQL Injection Security Assessment
**Assessment date:** 27 November 2026

