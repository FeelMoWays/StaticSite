
import unittest
from textnode import TextNode, TextType
from split_delimiter import text_to_textnodes,markdown_to_blocks


def test_plain_text():
    text = "Hello world"
    expected = [
        TextNode("Hello world", TextType.TEXT)
    ]
    assert text_to_textnodes(text) == expected


def test_bold():
    text = "This is **bold** text"
    expected = [
        TextNode("This is ", TextType.TEXT),
        TextNode("bold", TextType.BOLD),
        TextNode(" text", TextType.TEXT),
    ]
    assert text_to_textnodes(text) == expected


def test_italic():
    text = "This is _italic_ text"
    expected = [
        TextNode("This is ", TextType.TEXT),
        TextNode("italic", TextType.ITALIC),
        TextNode(" text", TextType.TEXT),
    ]
    assert text_to_textnodes(text) == expected


def test_code():
    text = "Run `print('hello')` here"
    expected = [
        TextNode("Run ", TextType.TEXT),
        TextNode("print('hello')", TextType.CODE),
        TextNode(" here", TextType.TEXT),
    ]
    assert text_to_textnodes(text) == expected


def test_image():
    text = "Look at this ![obi wan](image.png)"
    expected = [
        TextNode("Look at this ", TextType.TEXT),
        TextNode("obi wan", TextType.IMAGE, "image.png"),
    ]
    assert text_to_textnodes(text) == expected


def test_link():
    text = "Visit [Boot.dev](https://boot.dev)"
    expected = [
        TextNode("Visit ", TextType.TEXT),
        TextNode("Boot.dev", TextType.LINK, "https://boot.dev"),
    ]
    assert text_to_textnodes(text) == expected


def test_multiple_formatting():
    text = "This is **bold**, _italic_, and `code`."
    expected = [
        TextNode("This is ", TextType.TEXT),
        TextNode("bold", TextType.BOLD),
        TextNode(", ", TextType.TEXT),
        TextNode("italic", TextType.ITALIC),
        TextNode(", and ", TextType.TEXT),
        TextNode("code", TextType.CODE),
        TextNode(".", TextType.TEXT),
    ]
    assert text_to_textnodes(text) == expected


def test_multiple_links_and_images():
    text = "![cat](cat.png) and [dog](dog.com)"
    expected = [
        TextNode("cat", TextType.IMAGE, "cat.png"),
        TextNode(" and ", TextType.TEXT),
        TextNode("dog", TextType.LINK, "dog.com"),
    ]
    assert text_to_textnodes(text) == expected


def test_adjacent_formatting():
    text = "**bold**_italic_`code`"
    expected = [
        TextNode("bold", TextType.BOLD),
        TextNode("italic", TextType.ITALIC),
        TextNode("code", TextType.CODE),
    ]
    assert text_to_textnodes(text) == expected


def test_assignment_example():
    text = (
        "This is **text** with an _italic_ word and a `code block` "
        "and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
        "and a [link](https://boot.dev)"
    )

    expected = [
        TextNode("This is ", TextType.TEXT),
        TextNode("text", TextType.BOLD),
        TextNode(" with an ", TextType.TEXT),
        TextNode("italic", TextType.ITALIC),
        TextNode(" word and a ", TextType.TEXT),
        TextNode("code block", TextType.CODE),
        TextNode(" and an ", TextType.TEXT),
        TextNode(
            "obi wan image",
            TextType.IMAGE,
            "https://i.imgur.com/fJRm4Vk.jpeg",
        ),
        TextNode(" and a ", TextType.TEXT),
        TextNode("link", TextType.LINK, "https://boot.dev"),
    ]

    assert text_to_textnodes(text) == expected

class TestMarkdownToBlocks(unittest.TestCase):

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)

        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_excessive_newlines(self):
        md = "First block\n\n\n\nSecond block\n\n\nThird block"

        self.assertEqual(
            markdown_to_blocks(md),
            ["First block", "Second block", "Third block"],
        )

    def test_leading_and_trailing_whitespace(self):
        md = "\n\n  First block  \n\n  Second block  \n\n"

        self.assertEqual(
            markdown_to_blocks(md),
            ["First block", "Second block"],
        )

    def test_empty_markdown(self):
        self.assertEqual(markdown_to_blocks(""), [])

    def test_whitespace_only(self):
        self.assertEqual(markdown_to_blocks("   \n\n   "), [])
