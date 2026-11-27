
import unittest

from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):

    def test_basic_title(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_title_with_whitespace(self):
        self.assertEqual(extract_title("#    Hello World   "), "Hello World")

    def test_title_after_content(self):
        markdown = """
Some paragraph.

# My Title

Some more content.
"""
        self.assertEqual(extract_title(markdown), "My Title")

    def test_ignores_h2(self):
        markdown = """
## Not a title

# Actual Title
"""
        self.assertEqual(extract_title(markdown), "Actual Title")

    def test_no_h1(self):
        with self.assertRaises(Exception):
            extract_title("## Only an h2 heading")

    def test_empty_markdown(self):
        with self.assertRaises(Exception):
            extract_title("")


if __name__ == "__main__":
    unittest.main()
