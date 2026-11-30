import json
import sys

from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen

BASE_URL = "http://127.0.0.1:5001/search"

tests = [
    {
        "name": "Normal Alice search",
        "username": "alice",
        "expected_count": 1,
        "expected_user": "alice",
    },
    {
        "name": "Normal Bob search",
        "username": "bob",
        "expected_count": 1,
        "expected_user": "bob",
    },
    {
        "name": "Unknown username",
        "username": "unknown",
        "expected_count": 0,
        "expected_user": None,
    },
    {
        "name": "SQL injection attempt is safely handled",
        "username": "' OR '1'='1' --",
        "expected_count": 0,
        "expected_user": None,
    },
]


def search_user(username):
    params = urlencode({"username": username})
    url = f"{BASE_URL}?{params}"

    with urlopen(url, timeout=5) as response:
        return json.loads(response.read().decode("utf-8"))


def main():
    passed = 0
    failed = 0

    for test in tests:
        try:
            results = search_user(test["username"])

            count_correct = (
                len(results) == test["expected_count"]
            )

            if test["expected_user"] is None:
                user_correct = True
            else:
                user_correct = (
                    len(results) > 0
                    and results[0]["username"]
                    == test["expected_user"]
                )

            if count_correct and user_correct:
                print(f"PASS: {test['name']}")
                passed += 1
            else:
                print(f"FAIL: {test['name']}")
                print(f"Expected count: {test['expected_count']}")
                print(f"Actual results: {results}")
                failed += 1

        except (URLError, TimeoutError, ValueError) as error:
            print(f"FAIL: {test['name']} - {error}")
            failed += 1

    print(f"\nResults: {passed}/{len(tests)} tests passed.")
    print(f"Failures: {failed}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
