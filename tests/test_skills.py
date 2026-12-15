import unittest
from examples.slices import SKILL, lookup


class Skills(unittest.TestCase):
    def test_catalog(self):
        root = SKILL.parents[2]
        files = list((root / "skills").glob("*/SKILL.md"))
        self.assertGreaterEqual(len(files), 4)
        for path in files:
            with self.subTest(skill=path.parent.name):
                header, body = path.read_text(encoding="utf8").split("\n---\n", 1)
                self.assertIn("name: " + path.parent.name, header.splitlines())
                self.assertRegex(header, r"(?m)^description: \S")
                self.assertTrue(body.strip())
                self.assertIn(path.relative_to(root).as_posix(),
                              (root / "README.zh-CN.md").read_text(encoding="utf8"))

    def test_recommendations(self):
        for goal, expected in [("CONTROLLER", "@WebMvcTest"), ("dialect", "Testcontainers"),
                               ("pure logic", "JUnit")]:
            with self.subTest(goal=goal):
                self.assertTrue(any(expected in use for _, use, _ in lookup(goal)))
        self.assertEqual(list(lookup("unmatched-goal")), [])
