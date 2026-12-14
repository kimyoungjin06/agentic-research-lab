from copy import deepcopy
import unittest
from scripts.review import ROLES, check


class ReviewTest(unittest.TestCase):
    def test_reviews(self):
        data = {r: dict(agent=r, evidence="실행 로그 대조", independent=True,
                        decision="pass", open=[]) for r in ROLES}
        data["tree"] = "abc"
        check(data, "abc")
        with self.assertRaises(ValueError):
            check(data, "new")
        for key, value in (("agent", "design"), ("decision", "fail"), ("open", ["단위"]),
                           ("independent", False), ("evidence", " ")):
            copy = deepcopy(data)
            copy["content"][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                check(copy, "abc")
        del data["practice"]
        with self.assertRaises(ValueError):
            check(data, "abc")
