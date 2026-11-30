import json
import unittest
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen

VULNERABLE_URL = "http://127.0.0.1:5002/search"
REMEDIATED_URL = "http://127.0.0.1:5001/search"

PAYLOAD = "' OR '1'='1' --"


def search(base_url, username):
    query = urlencode({"username": username})
    url = f"{base_url}?{query}"

    with urlopen(url, timeout=5) as response:
        return json.loads(response.read().decode("utf-8"))


class SQLInjectionAssessmentTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        for endpoint in [
            "http://127.0.0.1:5001/",
            "http://127.0.0.1:5002/",
        ]:
            try:
                with urlopen(endpoint, timeout=5):
                    pass
            except URLError as error:
                raise RuntimeError(
                    f"Application unavailable: {endpoint}: {error}"
                ) from error

    def test_vulnerable_normal_alice_search(self):
        results = search(VULNERABLE_URL, "alice")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["username"], "alice")

    def test_vulnerable_injection_returns_all_three_records(self):
        results = search(VULNERABLE_URL, PAYLOAD)
        usernames = {item["username"] for item in results}

        self.assertEqual(len(results), 3)
        self.assertEqual(usernames, {"alice", "bob", "charlie"})

    def test_remediated_normal_alice_search(self):
        results = search(REMEDIATED_URL, "alice")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["username"], "alice")

    def test_remediated_injection_returns_no_records(self):
        results = search(REMEDIATED_URL, PAYLOAD)
        self.assertEqual(results, [])

    def test_remediated_unknown_username_returns_no_records(self):
        results = search(REMEDIATED_URL, "unknown-user")
        self.assertEqual(results, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
