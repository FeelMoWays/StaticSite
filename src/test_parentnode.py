import unittest

from parentnode import ParentNode
from leafnode import LeafNode


class TestParentNode(unittest.TestCase):

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])

        self.assertEqual(
            parent_node.to_html(),
            "<div><span>child</span></div>"
        )

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])

        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>"
        )

    def test_to_html_with_multiple_children(self):
        child1 = LeafNode("span", "first")
        child2 = LeafNode("span", "second")
        child3 = LeafNode("b", "third")

        parent = ParentNode("div", [child1, child2, child3])

        self.assertEqual(
            parent.to_html(),
            "<div><span>first</span><span>second</span><b>third</b></div>"
        )

    def test_to_html_with_empty_children(self):
        parent = ParentNode("div", [])

        self.assertEqual(parent.to_html(), "<div></div>")

    def test_to_html_with_missing_tag(self):
        parent = ParentNode("div", [])
        parent.tag = None

        with self.assertRaises(ValueError):
            parent.to_html()

    def test_to_html_with_missing_children(self):
        parent = ParentNode("div", [])
        parent.children = None

        with self.assertRaises(ValueError):
            parent.to_html()

    def test_to_html_with_props(self):
        child = LeafNode("span", "Hello")
        parent = ParentNode(
            "div",
            [child],
            {"class": "container", "id": "main"}
        )

        self.assertEqual(
            parent.to_html(),
            '<div class="container" id="main"><span>Hello</span></div>'
        )

    def test_to_html_with_deep_nesting(self):
        node = ParentNode(
            "div",
            [
                ParentNode(
                    "section",
                    [
                        ParentNode(
                            "article",
                            [
                                LeafNode("p", "Deeply nested")
                            ]
                        )
                    ]
                )
            ]
        )

        self.assertEqual(
            node.to_html(),
            "<div><section><article><p>Deeply nested</p></article></section></div>"
        )


if __name__ == "__main__":
    unittest.main()