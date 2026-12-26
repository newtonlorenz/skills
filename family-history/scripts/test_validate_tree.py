"""Synthetic regression checks. Run with python3 -B scripts/test_validate_tree.py."""
import json
import unittest
from pathlib import Path

from validate_tree import check, unique


class TreeChecks(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / "references" / "example.json"
        self.tree = json.loads(path.read_text(encoding="utf-8"))
        self.links = self.tree["links"]
        self.people = self.tree["people"]

    def test_example(self):
        errors, warnings = check(self.tree)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)

    def test_bad_values(self):
        for item, field, value in [
            (self.people[0], "id", "p2"), (self.people[0], "born", True),
            (self.people[1], "died", 1800), (self.people[0], "born", 1842),
            (self.people[0], "aliases", "A"), (self.links[0], "to", "p1"),
            (self.links[0], "to", "absent"), (self.links[0], "from", []),
            (self.links[0], "citation", " "), (self.links[0], "role", "other"),
            (self.links[0], "status", "sure")
        ]:
            with self.subTest(field=field, value=value):
                original = item[field]
                item[field] = value
                self.assertTrue(check(self.tree)[0])
                item[field] = original

    def test_duplicate_keys(self):
        with self.assertRaises(ValueError):
            json.loads('{"people":[],"people":[]}', object_pairs_hook=unique)

    def test_partner_order(self):
        self.links[:] = [dict(self.links[0], role="partner")]
        self.assertFalse(check(self.tree)[0])
        self.links.append({**self.links[-1], "from": "p2", "to": "p1"})
        self.assertTrue(check(self.tree)[0])

    def test_shared_ancestor_then_cycle(self):
        self.people.append({"id": "p4", "name": "Example C"})
        self.links.clear()
        for a, b in [(1, 2), (1, 3), (2, 4), (3, 4), (4, 1)]:
            self.links.append({"from": f"p{a}", "to": f"p{b}", "role": "biological",
                               "citation": "Synthetic record", "status": "supported"})
            if b != 1:
                self.assertEqual(check(self.tree), ([], []))
        self.assertIn("cycle", check(self.tree)[0][0])

    def test_competing_parents(self):
        self.people.append({"id": "p4", "name": "Example D"})
        for key in ("p3", "p4"):
            self.links.append({**self.links[0], "from": key, "status": "supported"})
        errors, warnings = check(self.tree)
        self.assertFalse(errors)
        self.assertEqual(len(warnings), 2)


    def test_viewer(self):
        from view_tree import render
        self.people.append({"id": "p4", "name": "<script>fiction</script>"})
        self.links[0]["citation"] = "<img src=x>"
        html = "".join(render(self.tree))
        self.assertIn("No recorded links", html)
        self.assertIn("&lt;script&gt;fiction", html)
        self.assertNotIn("<img src=x>", html)
        self.assertEqual(html.count("&lt;img src=x&gt;"), 2)
        self.assertEqual(html.count("<strong>probable</strong>"), 2)
        self.assertIn('href="#p-p2"', html)


if __name__ == "__main__":
    unittest.main()
