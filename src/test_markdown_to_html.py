
import unittest

from mardown_to_html import markdown_to_html_node


class TestMarkdownToHTMLNode(unittest.TestCase):

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here
"""
        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p>"
            "<p>This is another paragraph with <i>italic</i> text and "
            "<code>code</code> here</p></div>"
        )

    def test_codeblock(self):
        md = """```
This is text that _should_ remain
the **same** even with inline stuff
```"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><pre><code>This is text that _should_ remain\n"
            "the **same** even with inline stuff\n</code></pre></div>"
        )

    def test_heading(self):
        md = "# Heading 1"

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><h1>Heading 1</h1></div>"
        )

    def test_unordered_list(self):
        md = """- Apple
- Banana
- Orange"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><ul><li>Apple</li><li>Banana</li>"
            "<li>Orange</li></ul></div>"
        )

    def test_ordered_list(self):
        md = """1. First
2. Second
3. Third"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><ol><li>First</li><li>Second</li>"
            "<li>Third</li></ol></div>"
        )

    def test_quote(self):
        md = """> This is a quote
> with multiple lines"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><blockquote>This is a quote\nwith multiple lines"
            "</blockquote></div>"
        )

    def test_mixed_blocks(self):
        md = """# Title

A paragraph.

- One
- Two

> A quote"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><h1>Title</h1><p>A paragraph.</p>"
            "<ul><li>One</li><li>Two</li></ul>"
            "<blockquote>A quote</blockquote></div>"
        )


if __name__ == "__main__":
    unittest.main()
